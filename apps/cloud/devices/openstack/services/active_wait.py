#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   schemas.py
@Time    :   2023/06/09 11:19:10
@Author  :   lian
@Version :   1.0
@Desc    :   None
"""
import time
import json
from openstack import exceptions

from utils.loggers import logger
from apps.cloud.cruds.instance import instance_db, image_db, network_port_db, network_db, subnet_db, volume_db, host_db, flavor_db

from ..rsync.instance_sync import instance_sync
from ..rsync.image_sync import image_sync
from ..rsync.volume_sync import volume_sync
from ..active.volume import volume_actives
from db.database import get_dbs
from apps.cloud.devices.openstack.active.instance import instance_active
from apps.cloud.devices.openstack.active.image import image_actives
from apps.cloud.devices.openstack.active.flavor import flavor_actives
from apps.cloud.devices.openstack.active.network import network_active, netport_active
from apps.cloud.devices.openstack.active.volume import volume_actives


def delete_instance_clear(db, instance, opensdk):
    volume_ = volume_db.get_list(db=db, page=0, filters={'instance_uuid': instance.id})
    volume_data = volume_['dataList']
    for i in volume_data:
        if i.is_bootable:
            if not i.volume_snapshots:
                volume_db.remove(db=db, id=i.id)
            else:
                _volume = volume_actives.get_one(opensdk, i.volume_uuid)
                volume_sync(_volume, db=db, update=True, volume_db=volume_db)
        else:
            _volume = volume_actives.get_one(opensdk, i.volume_uuid)
            volume_sync(_volume, db=db, update=True, volume_db=volume_db)
    netprot_ = network_port_db.get_list(db=db, page=0, filters={'device_id': instance.id})
    netprot_data = netprot_['dataList']
    for net in netprot_data:
        netport_active.openstack_delete_netport(opensdk, net.port_uuid, is_except=False)
        network_port_db.remove(db=db, id=net.id)


def wait_delete_all_openstack(opensdk, user_id):
    db = get_dbs()
    filters = {'user_id': user_id}
    user_instance = instance_db.get_data(db=db, filters=filters)

    for instance in user_instance:
        instance_db.update_one(db=db, db_obj=instance, obj_in={"status": 'DELETING'})
        instance_active.instance_delete(opensdk=opensdk, instance_uuid=instance.instance_uuid)
        instance_del = opensdk.conn.compute.find_server(instance.instance_uuid)
        opensdk.conn.compute.wait_for_delete(instance_del, interval=2, wait=300)
        instance_db.remove(db=db, id=instance.id)
        # port
        netprot_ = network_port_db.get_list(db=db, page=0, filters={'device_id': instance.instance_uuid})
        netprot_data = netprot_['dataList']
        for net in netprot_data:
            network_port_db.remove(db=db, id=net.id)
        # volume
        volume_ = volume_db.get_list(db=db, page=0, filters={'instance_uuid': instance.instance_uuid})
        volume_data = volume_['dataList']
        for i in volume_data:
            if i.is_bootable:
                volume_db.remove(db=db, id=i.id)
            else:
                _volume = volume_actives.get_one(opensdk, i.volume_uuid)
                volume_sync(_volume, db=db, update=True, volume_db=volume_db)
    user_flavor = flavor_db.get_data(db=db, filters=filters)
    for i in user_flavor:
        flavor_actives.openstack_delete_flavor(opensdk, i.flavor_uuid)
        flavor_db.remove(db=db, id=i.id)
    user_volumes = volume_db.get_data(db=db, filters=filters)
    for v in user_volumes:
        if v.status == "available":
            volume_actives.delete(opensdk=opensdk, uuid=v.volume_uuid)
            volume_db.remove(db=db, id=v.id)
    user_image = image_db.get_data(db=db, filters=filters)
    for image in user_image:
        image_actives.delete(opensdk, image.image_uuid)
        image_db.remove(db=db, id=image.id)
    _net = network_db.get_data(db=db, filters=filters)
    for net in _net:
        network_active.openstack_delete_net(opensdk=opensdk, net_uuid=net.net_uuid)
        network_db.remove(db=db, id=net.id)
    db.close()
    opensdk.close()
    return ''


def wait_instance_status(opensdk, instance, db, db_obj, status="ACTIVE", active=''):
    try:
        if isinstance(instance, str):
            instance = opensdk.conn.compute.get_server(instance)
        if instance is None:
            instance = opensdk.conn.compute.find_server(db_obj['instance_uuid'])
        if active == "DELETED":
            opensdk.conn.compute.wait_for_delete(instance, interval=2, wait=300)
            delete_instance_clear(db, instance, opensdk)
            instance_db.remove(db=db, id=db_obj['id'])
        elif status == "VERIFY_RESIZE":
            instance = opensdk.conn.compute.wait_for_server(instance, status=status, failures=['ERROR'], interval=2)
            opensdk.conn.compute.confirm_server_resize(instance)
            instance = opensdk.conn.compute.wait_for_server(instance, status='ACTIVE', failures=['ERROR'], interval=2)
            instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': status})
        else:
            opensdk.conn.compute.wait_for_server(instance, status=status, failures=['ERROR'], interval=2, wait=360)
            instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': status})
        opensdk.close()
    except exceptions.ResourceNotFound:
        instance_db.remove(db=db, id=db_obj['id'])
        db.close()
        opensdk.close()
    except Exception as e:
        db.close()
        opensdk.close()
        logger.error(e)
        data = None


def wait_instance_create(opensdk, instance, db, db_obj, disk_data=None, user_id=1, cloud=None):
    # 异步任务的代码
    try:
        vms = opensdk.conn.compute.wait_for_server(instance, status='ACTIVE', failures=['ERROR'], interval=10, wait=300)
        ports = opensdk.conn.network.ports(details=True, all_projects=all, device_id=vms.id)
        for i in ports:
            data_add = {'network_id': i.network_id, 'port_uuid': i.id, 'device_owner': i.device_owner,
                        'status': 'ACTIVE', 'mac_address': i.mac_address, 'create_time': int(time.time()), 'device_id': i.device_id,
                        "instance_uuid": i.device_id, "fixed_ips": json.dumps(i.fixed_ips), "user_id": user_id, 'port_type': 'no'}
            print(data_add)
            network_port_db.create_one(db=db, obj_in=data_add)
        if vms.attached_volumes:
            one_volume = volume_db.get_filter(db=db, filters={'volume_uuid': vms.attached_volumes[0]['id']})
            if one_volume:
                volume_db.update_one(db=db, db_obj=one_volume, obj_in={'user_id': user_id})
            else:
                volume_db.create_one(db=db, obj_in={'volume_name': 'os_disk', 'user_id': user_id, 'create_time': int(time.time()),
                                                    'volume_uuid': vms.attached_volumes[0]['id'], 'instance_uuid': '',
                                                    'status': 'available', 'is_bootable': 1})
            volume_sync(vms.attached_volumes[0]['id'], db=db, opensdk=opensdk, update=True, volume_db=volume_db, cloud=cloud)
        if disk_data:
            data = instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': 'attaching'})
            for disk in disk_data:
                volume = volume_actives.openstack_create_volume(opensdk, size=disk['size'], name=disk.get('name', 'disk'))
                one_volume = volume_db.get_filter(db=db, filters={'volume_uuid': volume.id})
                if one_volume:
                    volume_db.update_one(db=db, db_obj=one_volume, obj_in={'user_id': user_id})
                else:
                    volume_db.create_one(db=db, obj_in={'volume_name': disk.get('name', 'disk'), 'size': disk.get('size'), 'user_id': user_id,
                                                        'create_time': int(time.time()), 'volume_uuid': volume.id, 'instance_uuid': '',
                                                        'status': 'available'})
                img = volume_actives.openstack_attachment_volume(opensdk, server=vms.id, volume=volume.id)
                volume_sync(img, db=db, update=True, volume_db=volume_db,cloud=cloud)
            data = instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': vms.status})
        instance_sync(vms, db=db, opensdk=opensdk, update=True, instance_db=instance_db, cloud=cloud)
        # instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': "ACTIVE"})
        opensdk.close()
    except Exception as e:
        opensdk.close()
        instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': "ERROR"})
        logger.error(e)
        return e


def wait_image_import(opensdk, image, db, db_obj):
    # 异步任务的代码
    try:
        img = opensdk.conn.image.wait_for_task(image, status='active', failures=['ERROR'], interval=10, wait=3000)
        if img:
            update = {
                "size": img.size,
                "image_uuid": img.id,
                "status": img.status
            }
        else:
            update = {
                "image_uuid": img.id,
                "status": img.status
            }
        data = image_db.update_one(db=db, db_obj=db_obj, obj_in=update)
        opensdk.close()
    except Exception as e:
        logger.error(e)
        opensdk.close()
        data = None
    return data


def wait_image_status(opensdk, image, db, db_obj, status, active=''):
    try:
        if isinstance(image, str):
            image = opensdk.conn.image.find_image(image)
        if active == "delete":
            image = opensdk.conn.image.delete_image(image)
            if image is None:
                image_db.remove(db=db, id=db_obj.get('id'))
        else:
            image = opensdk.conn.image.wait_for_task(image, status=status, failures=['ERROR'], interval=10, wait=3000)
            image_sync(image, db=db, update=True, image_db=image_db)
        opensdk.close()
        return image
    except exceptions.ResourceNotFound as e:
        logger.error(e)
        opensdk.close()
        if active == 'delete':
            image_db.remove(db=db, id=db_obj.get('id'))
        return None
    except Exception as e:
        opensdk.close()
        logger.error(e)
        return None


def wait_volume_status(opensdk, volume, db, db_obj, status, active=''):
    try:
        if isinstance(volume, str):
            volume = opensdk.conn.block_storage.get_volume(volume)
        if active == 'delete':
            volume = opensdk.conn.block_storage.wait_for_delete(volume)
            volume_db.remove(db=db, id=db_obj.get('id'))
            return True
        if active == 'add':
            volume = opensdk.conn.block_storage.wait_for_status(volume, status=status)
            volume_sync(volume, db=db, update=True)
            return True
        volume = opensdk.conn.block_storage.wait_for_status(volume, status=status)
        volume_sync(volume, db=db, update=True, volume_db=volume_db)
        return volume
    except exceptions.ResourceNotFound:
        opensdk.close()
        if active == 'delete':
            volume_db.remove(db=db, id=db_obj.get('id'))
    except Exception as e:
        opensdk.close()
        logger.error(e)
    return ''


def wait_network_port_status(opensdk, networkport=None, db=None, subnet=None, _user=None, status="ACTIVE", active=''):
    try:
        if isinstance(networkport, str):
            networkport = opensdk.conn.network.get_port(networkport)
        for i in range(10):
            time.sleep(5)
            if active == "add_subnet":
                ports = opensdk.conn.network.ports(details=True, all_projects=all, network_id=subnet.network_id)
                if ports:
                    for i in ports:
                        if i.device_owner == 'network:dhcp':
                            port_obj = network_port_db.get_filter(db=db, filters={'port_uuid': i.id})
                            data_add = {'network_id': i.network_id, "subnet_uuid": subnet.id, 'port_uuid': i.id, 'device_owner': 'network:dhcp',
                                        'status': 'ACTIVE', 'mac_address': i.mac_address,
                                        "fixed_ips": json.dumps(i.fixed_ips), "user_id": _user}
                            if port_obj:
                                network_port_db.update_one(db=db, db_obj=port_obj, obj_in=data_add)
                            else:
                                data_add['create_time'] = int(time.time())
                                network_port_db.create_one(db=db, obj_in=data_add)
                else:
                    wait_network_port_status(opensdk, networkport, db, subnet=subnet, _user=_user, status="ACTIVE", active='')
        opensdk.close()
        return networkport
    except exceptions.ResourceNotFound as e:
        opensdk.close()
        logger.error(e)
    except Exception as e:
        opensdk.close()
        logger.error(e)
    return ''
