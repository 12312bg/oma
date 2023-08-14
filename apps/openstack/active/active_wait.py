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
from apps.openstack.crud import instance_db, image_db, network_port_db, volume_db, host_db, resource_db, flavor_db
from utils.loggers import logger
from openstack import exceptions
from apps.openstack.rsync.instance_sync import instance_sync
from apps.openstack.rsync.image_sync import image_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.active.volume import volume_actives


def delete_instance_clear(db, instance):
    volume_ = volume_db.get_list(db=db, page=0, filters={'instance_uuid': instance.id})
    volume_data = volume_['dataList']
    for i in volume_data:
        _volume = volume_actives.get_one(i.volume_uuid)
        volume_sync(_volume)
    netprot_ = network_port_db.get_list(db=db, page=0, filters={'instance_uuid': instance.id})
    netprot_data = netprot_['dataList']
    for net in netprot_data:
        network_port_db.remove(db=db, id=net.id)


def wait_instance_status(opensdk, instance, db, db_obj, status="ACTIVE"):
    try:
        if isinstance(instance, str):
            instance = opensdk.conn.compute.get_server(instance)
        if instance is None:
            instance = opensdk.conn.compute.find_server(db_obj['instance_uuid'])
        if status == "DELETED":
            opensdk.conn.compute.wait_for_delete(instance, interval=2, wait=300)
            instance_db.remove(db=db, id=db_obj['id'])
            delete_instance_clear(db, instance)
        elif status == "VERIFY_RESIZE":
            instance = opensdk.conn.compute.wait_for_server(instance, status=status, failures=['ERROR'], interval=2)
            opensdk.conn.compute.confirm_server_resize(instance)
            instance = opensdk.conn.compute.wait_for_server(instance, status='ACTIVE', failures=['ERROR'], interval=2)
            instance_sync(instance)
        else:
            opensdk.conn.compute.wait_for_server(instance, status=status, failures=['ERROR'], interval=2)
            instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': status})
    except exceptions.ResourceNotFound:
        instance_db.remove(db=db, id=db_obj['id'])
    except Exception as e:
        logger.error(e)
        data = None


def wait_instance_create(opensdk, instance, db, db_obj, disk_data=None):
    # 异步任务的代码
    try:
        vms = opensdk.compute.wait_for_server(instance, status='ACTIVE', failures=['ERROR'], interval=10, wait=300)
        ipv4 = ''
        ipv4_mac = ''
        ipv6 = ''
        ipv6_mac = ''
        for i in vms.addresses:
            if vms.addresses[i][0]['version'] == 4:
                ipv4 = vms.addresses[i][0]['addr']
                ipv4_mac = vms.addresses[i][0]['OS-EXT-IPS-MAC:mac_addr']
            if vms.addresses[i][0]['version'] == 6:
                ipv6 = vms.addresses[i][0]['addr']
                ipv6_mac = vms.addresses[i][0]['OS-EXT-IPS-MAC:mac_addr']
        request_data = {
            "status": vms.status,
            "host_id": vms.host_id,
            "instance_name": vms.instance_name,
            "power_state": vms.power_state,
            "ipv4": ipv4,
            "ipv4_mac": ipv4_mac,
            "ipv6": ipv6,
            "ipv6_mac": ipv6_mac
        }
        # data = instance_db.update_one(db=db, db_obj=db_obj, obj_in=request_data)
        if disk_data:
            data = instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': 'attaching'})
            for disk in disk_data:
                volume = volume_actives.openstack_create_volume(size=disk['size'], name=disk.get('name', 'disk'))
                volume_actives.openstack_attachment_volume(server=vms.id, volume=volume.id)
            data = instance_db.update_one(db=db, db_obj=db_obj, obj_in={'status': vms.status})
        instance_sync(vms, db=db)
    except Exception as e:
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
    except Exception as e:
        logger.error(e)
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
            image_sync(image, db=db)
        return image
    except exceptions.ResourceNotFound as e:
        logger.error(e)
        if active == 'delete':
            image_db.remove(db=db, id=db_obj.get('id'))
        return None
    except Exception as e:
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
            volume_sync(volume, db=db)
            return True
        volume = opensdk.conn.block_storage.wait_for_status(volume, status=status)
        volume_sync(volume)
        return volume
    except exceptions.ResourceNotFound:
        if active == 'delete':
            volume_db.remove(db=db, id=db_obj.get('id'))
    except Exception as e:
        logger.error(e)
    return ''


def wait_network_port_status(opensdk, networkport, status, active=''):
    try:
        if isinstance(networkport, str):
            networkport = opensdk.conn.network.get_port(networkport)
        for i in range(10):
            time.sleep(5)
            port = opensdk.conn.network.get_port(networkport.id)
            if port.status == status:
                instance_sync()
                return ''
            else:
                pass
        return networkport
    except exceptions.ResourceNotFound as e:
        logger.error(e)
    except Exception as e:
        logger.error(e)
    return ''
