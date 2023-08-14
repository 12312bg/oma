#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routes.py
@Time    :   2023/06/09 15:20:00
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
import time, json, os
import base64
import uuid
from rich import print
from starlette.requests import Request
from fastapi import BackgroundTasks, UploadFile, Form
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from .crud import instance_db, image_db, net_db, volume_db, host_db, resource_db, flavor_db, cluster_db, subnet_db, safe_group_db, safe_group_rule_db, \
    network_nat_db, network_port_db
from .schemas import PageList, DataInfo, DataDelete, OpenstackHostCreate, OpenstackFlavorCreate, \
    OpenstackInstanceCreate, OpenstackResourcesCreate, OpenstackImageCreate, \
    OpenstackInstanceUpdate, \
    OpenstackNetUpdate, OpenstackNetCreate, OpenstackHostUpdate, OpenstackImageUpdate, OpenstackFlavorUpdate, \
    OpenstackVolumeUpdate, OpenstackVolumeCreate, \
    OpenstackResourcesUpdate, VolumeAttachment, VolumeActive, InstanceOsActive, InstanceUUID, ClusterUpdate, ClusterCreate, OpenstackNatUpdate, \
    OpenstackNatCreate, OpenstackGroupCreate, OpenstackGroupRuleCreate, OpenstackGroupRuleUpdate, OpenstackGroupUpdate, OpenstackSubNetCreate, \
    OpenstackSubNetUpdate, \
    OpenstackNetPortUpdate, OpenstackNetPortCreate, OpnestackNetportAttach
from .openstakapis import get_openstacksdk
from apps.openstack.active.active_wait import wait_instance_create, wait_instance_status, wait_image_import, wait_image_status, \
    wait_volume_status
from apps.common.depends import check_permission, get_active_user, insert_log
from .libs import check_flavor
from apps.user.crud import users_db
from .openstack_active import OpenstackActive
from apps.openstack.active.instance import instance_active
from apps.openstack.active.volume import volume_actives
from apps.openstack.active.image import image_actives
from apps.openstack.active.network import sub_network_active, network_active, netport_active
from apps.openstack.rsync.image_sync import image_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.rsync.all_sync import allsync
from core.config import settings

# from . import opensdk

opensdk = get_openstacksdk()
background_tasks = BackgroundTasks()
instance_router = APIRouter(tags=['instance'])
image_router = APIRouter(tags=['images'])
net_router = APIRouter(tags=['net'])
volume_router = APIRouter(tags=['volume'])
host_router = APIRouter(tags=['host'])
flavor_router = APIRouter(tags=['flavor'])
resource_router = APIRouter(tags=['resource'])
safe_router = APIRouter(tags=['resource'])


# username = 'admin'
# password = 'nimda@2021'
# user_domain_name = 'Default'
# project_name = 'admin'
# project_domain_name = 'Default'
# auth_url = 'http://172.26.5.220:35357/v3'


@instance_router.post("/instance/list", dependencies=[Depends(check_permission(["vms:instance:list"]))], summary="云主机列表")
async def instance_list(request_data: PageList, db=Depends(get_db)):
    filters = {}
    filters_exp = []
    if request_data.instance_uuid:
        filters['instance_uuid'] = request_data.instance_uuid
    if request_data.name:
        filters['name'] = request_data.name
    if request_data.ip:
        filters_exp.append({'name': 'instance_ip', 'exp': 'like', 'value': request_data.ip})
    data = instance_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id', filters=filters, filters_exp=filters_exp)
    for i in data['dataList']:
        user_obj = users_db.get(db=db, id=i.user_id)
        _image = image_db.get_filter(db=db, filters={'image_uuid': i.image_id})
        _host = host_db.get_filter(db=db, filters={'host_uuid': i.host_id})
        i.user_name = user_obj.user_name
        i.ip = []
        try:
            i.ipv4 = json.loads(i.ipv4)
            i.ipv4_mac = json.loads(i.ipv4_mac)
            i.ipv6_mac = json.loads(i.ipv6_mac)
            i.ipv6 = json.loads(i.ipv6)
            i.networks_names = json.loads(i.networks_names)
            for ipp in i.ipv4:
                i.ip.append(ipp)
            for ipp in i.ipv6:
                i.ip.append(ipp)
        except:
            pass
        if _image:
            i.image_name = _image.name
        else:
            i.image_name = ''
    return respon_200(data=data)


@instance_router.post("/instance/add", dependencies=[Depends(check_permission(["vms:instance:add"]))], summary="云主机添加")
async def instance_add(request_data: OpenstackInstanceCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    # print(jsonable_encoder(request_data))
    # 类型
    basicSetting = jsonable_encoder(request_data.basicSetting)
    netSetting = jsonable_encoder(request_data.netSetting)
    systemSetting = jsonable_encoder(request_data.systemSetting)
    dataDisk = basicSetting['dataDisk']

    if basicSetting['isCustom']:
        flavor_data = {'ram': basicSetting['ram'], 'vcpus': basicSetting['vcpus'],
                       'disk': basicSetting['disk']}
        flavor_uuid = check_flavor(opensdk, flavor_data, db, _user.id)

    else:
        flavor_data = {'ram': basicSetting['currentSelect']['ram'], 'vcpus': basicSetting['currentSelect']['vcpus'],
                       'disk': basicSetting['currentSelect']['disk']}
        flavor_uuid = basicSetting['currentSelect']['flavor_uuid']

    # 网络
    networks_ids = [{"uuid": netSetting['net']['net_uuid']}]
    # 镜像
    image_uuid = request_data.basicSetting['image_uuid']
    # sys
    if systemSetting.get('loginPassword'):
        str_pwd = systemSetting.get('loginPassword')
    else:
        str_pwd = random_str(12)
    user_data = "#cloud-config\npassword: {0}\nchpasswd: {{ expire: False }}\n".format(str_pwd)
    b64_user_data = base64.b64encode(user_data.encode('utf-8')).decode('utf-8')
    for index, i in enumerate(systemSetting['hostList']):
        vm_query = {
            "name": i.get('name', f"cloud{index}"),
            "image_id": image_uuid,
            "networks": networks_ids,
            "flavor_id": flavor_uuid,
            "user_data": b64_user_data,
            "metadata": {'hostname': i.get('hostname', f"cloud{index}")}
        }
        if systemSetting['isCustomIp']:
            if i.get('ip'):
                networks = [{"uuid": networks_ids[0]['uuid'], "fixed_ip": i.get('ip')}]
                vm_query['networks'] = networks

        instance = opensdk.create_instance(**vm_query)
        request_data.admin_password = str_pwd
        request_data.status = 'BUILD'
        request_data.ram = flavor_data.get('ram')
        request_data.vcpus = flavor_data.get('vcpus')
        request_data.instance_uuid = instance.id
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        request_data.networks_ids = json.dumps([net_id['uuid'] for net_id in networks_ids])
        request_data.name = vm_query['name']
        request_data.image_id = vm_query['image_id']
        data = instance_db.create_one(db=db, obj_in=request_data)
        run_in_background(wait_instance_create, args=(opensdk.conn, instance, db, jsonable_encoder(data), dataDisk))
    return respon_200(data='')


@instance_router.post("/instance/delete", dependencies=[Depends(check_permission(["vms:instance:delete"]))], summary="云主机删除")
async def instance_delete(request_data: DataDelete, db=Depends(get_db)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=int(i))
        opensdk.conn.compute.delete_server(server=_instance.instance_uuid)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={"status": 'DELETING'})
        run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "DELETED"))
    return respon_200(data='')


@instance_router.post("/instance/info", dependencies=[Depends(check_permission(["vms:instance:info"]))], summary="云主机详情")
async def instance_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    # data = instance_db.get_one(db=db, id=request_data.id)
    if not request_data.id:
        return respon_2000(data='')
    _instance = instance_db.get(db=db, id=request_data.id)
    if _instance.instance_ip:
        _instance.instance_ip = json.loads(_instance.instance_ip)
    instance_data = jsonable_encoder(_instance)
    if instance_data.get('networks_ids'):
        networks_ids = json.loads(instance_data.get('networks_ids'))
    else:
        networks_ids = []
    _network = net_db.get_list(db=db, filters_exp=[{'name': 'net_uuid', 'exp': 'contain', 'value': networks_ids}])
    _image = image_db.get_filter(db=db, filters={'image_uuid': _instance.image_id})
    _volume = volume_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _netport = network_port_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _flavor = flavor_db.get_filter(db=db, filters={'flavor_uuid': _instance.flavor_id})
    new_data = {'base_info': jsonable_encoder(_instance),
                'network': jsonable_encoder(_network['dataList']),
                'image': jsonable_encoder(_image), 'flavor': jsonable_encoder(_flavor),
                "volume": jsonable_encoder(_volume['dataList']),
                'netport': jsonable_encoder(_netport['dataList'])}
    return respon_2000(data=new_data)


@instance_router.post("/instance/update", dependencies=[Depends(check_permission(["vms:instance:update"]))], summary="云主机更新")
async def instance_update(request_data: OpenstackInstanceUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    if request_data.name:
        instance_active.instance_rename(name=request_data.name, instance_uuid=_instance.instance_uuid)
    data = instance_db.update_one(db=db, obj_in=request_data, db_obj=_instance)
    return respon_200(data=data)


@instance_router.post("/instance/os/start", dependencies=[Depends(check_permission(["vms:instance:start"]))], summary="云主机操作(开机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        if _instance.status == "ACTIVE":
            return respon_2000(data='', msg='云主机已开机')
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STARTING"})
        instance = instance_active.instance_os_start(instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
        insert_log(request, _user, {'type': '云主机开机', 'message': f"ip:{','.join(_instance.ipv4)}"})
    return respon_2000(data='', msg='开机执行成功')


@instance_router.post("/instance/os/stop", dependencies=[Depends(check_permission(["vms:instance:shutdown"]))], summary="云主机操作(关机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        print(_instance.instance_uuid)
        if _instance.status == "SHUTOFF":
            return respon_2000(data='', msg='云主机已关机')
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STOPING"})
        instance = instance_active.instance_os_stop(instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "SHUTOFF"))
        insert_log(request, _user, {'type': '云主机关机', 'message': f"ip:{','.join(_instance.ipv4)}"})
    return respon_2000(data='', msg='关机执行成功')


@instance_router.post("/instance/os/reboot_soft", dependencies=[Depends(check_permission(["vms:instance:softreboot"]))], summary="云主机操作(软重启)")
async def instance_inf(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "SOFT_REBOOT"})
        instance = instance_active.instance_os_reboot(instance_uuid=_instance.instance_uuid, reboot_type="SOFT")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
    return respon_2000(data='', msg='软重启执行成功')


@instance_router.post("/instance/os/reboot_hard", dependencies=[Depends(check_permission(["vms:instance:hardreboot"]))], summary="云主机操作(硬重启)")
async def instance_inf(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "HARD_REBOOT"})
        instance = instance_active.instance_os_reboot(instance_uuid=_instance.instance_uuid, reboot_type="HARD")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
    return respon_2000(data='', msg='硬重启执行成功')


@instance_router.post("/instance/os/snapshot_image", dependencies=[Depends(check_permission(["vms:instance:snapshot_image"]))], summary="创建快照")
async def instance_inf(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'task_state': "image_uploading"})
    image = opensdk.conn.compute.create_server_image(server=_instance.instance_uuid, name=request_data.snapshot_name, wait=False)
    db_obj = image_sync(image, db)
    run_in_background(wait_image_status, args=(opensdk, image, db, db_obj, "active"))
    return respon_2000(data='')


@instance_router.post("/instance/resize", dependencies=[Depends(check_permission(["vms:instance:resize"]))], summary="实例变更")
async def instance_inf(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    print(jsonable_encoder(request_data))
    instance = instance_active.instance_resize(flavor_uuid=request_data.flavor_uuid, instance_uuid=_instance.instance_uuid)
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'RESIZE'})
    run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "VERIFY_RESIZE"))
    return respon_2000(data='')


@instance_router.post("/instance/rebuild", dependencies=[Depends(check_permission(["vms:instance:rebuild"]))], summary="实例变更")
async def instance_rebuild(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    print(jsonable_encoder(request_data))
    instance = instance_active.instance_rebuild(instance_uuid=_instance.instance_uuid, image_uuid=request_data.image_uuid)
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'REBUILD'})
    run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "ACTIVE"))
    return respon_2000(data='')


@instance_router.post("/instance/vnc", dependencies=[Depends(check_permission(["vms:instance:vnc"]))], summary="云主机vnc")
async def instance_vnc(request_data: InstanceOsActive, db=Depends(get_db), _user=Depends(get_active_user)):
    # data = image_db.get_list(db=db, page=request_data.page, size=request_data.size)
    params = {
        "os-getVNCConsole": {
            "type": "novnc"
        }
    }
    _instance = instance_db.get(db=db, id=request_data.id)
    ret = opensdk.console_url(params=params, uuid=_instance.instance_uuid)
    if ret.status_code == 200:
        return respon_2000(data={'url': ret.json()['console']['url'], 'name': _instance.name})
    else:
        return respon_200(code=4000, data='', msg='err')


# image_router
@image_router.post("/image/list", dependencies=[Depends(check_permission(["vms:image:list"]))], summary="镜像列表")
async def image_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = image_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@image_router.post("/image/option/list", summary="镜像列表")
async def image_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    new_data = {}
    data = image_db.get_list(db=db, page=0, size=request_data.size, sort='-id')
    for i in data['dataList']:
        if not i.os_type:
            i.os_type = 'other'
        if not i.os_type in new_data:
            new_data[i.os_type] = [i]
        else:
            new_data[i.os_type].append(i)
    return respon_200(data=new_data)


@image_router.post("/image/add", dependencies=[Depends(check_permission(["vms:image:add"]))], summary="镜像添加")
async def image_add(request_data: OpenstackImageCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    if request_data.hw_boot_menu:
        hw_boot_menu = 'true'
    else:
        hw_boot_menu = 'false'
    image_params = {
        "name": request_data.name,
        "container_format": request_data.container_format,
        "disk_format": request_data.disk_format,
        "visibility": request_data.visibility,
        "hw_disk_bus": request_data.hw_disk_bus,
        "hw_vif_model": request_data.hw_vif_model,
        "hw_video_model": request_data.hw_video_model,
        "hw_firmware_type": request_data.hw_firmware_type,
        "hw_cdrom_bus": request_data.hw_cdrom_bus,
        "hw_boot_menu": hw_boot_menu,
        "os_type": request_data.os_type,
        "os_distro": request_data.os_distro,
        "os_version": request_data.os_version,
        "hw_qemu_guest_agent": request_data.hw_qemu_guest_agent,
        "hw_scsi_model": request_data.hw_scsi_model,
        "allow_duplicates": True,
    }
    if request_data.image_soure == 'url':
        image = opensdk.create_image(url=request_data.image_soure_value, **image_params)
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        request_data.image_uuid = image.id
        request_data.status = image.id
        db_obj = image_db.create_one(db=db, obj_in=request_data)
        image_actives.openstack_import_image(
            image,
            method='web-download',
            uri=request_data.image_soure_value
        )
        db_obj = image_db.update_one(db=db, db_obj=db_obj, obj_in={'status': 'importing'})
        background_thread = run_in_background(wait_image_import, args=(opensdk, image, db, db_obj,))
    else:
        image = image_actives.create_image_local(filename=request_data.file_path, **image_params)
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        request_data.image_uuid = image.id
        request_data.status = image.id
        db_obj = image_db.create_one(db=db, obj_in=request_data)
        background_thread = run_in_background(wait_image_import, args=(opensdk, image, db, db_obj,))
    return respon_200(data='')


@image_router.post("/image/delete", dependencies=[Depends(check_permission(["vms:image:delete"]))], summary="镜像删除")
async def image_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _image = image_db.get_one(db=db, id=int(i))
        image_db.update_one(db=db, db_obj=_image, obj_in={'status': 'deleted'})
        if _image.image_uuid:
            image = opensdk.conn.image.delete_image(_image.image_uuid)
            if image is None:
                data = image_db.remove(db=db, id=int(i))
            # run_in_background(wait_image_status, args=(opensdk, _image.image_uuid, db, jsonable_encoder(_image), 'None', 'delete'))
        else:
            data = image_db.remove(db=db, id=int(i))
    return respon_200(data='data')


@image_router.post("/image/info", dependencies=[Depends(check_permission(["vms:image:info"]))], summary="镜像详情")
async def image_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = image_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@image_router.post("/image/update", dependencies=[Depends(check_permission(["vms:image:update"]))], summary="镜像更新")
async def image_update(request_data: OpenstackImageUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    open_data = {}
    open_dict = jsonable_encoder(request_data)
    for i in open_dict:
        if i == "id":
            pass
        elif i == "hw_boot_menu":
            if open_dict.get(i):
                open_data[i] = 'true'
            else:
                open_data[i] = 'false'
        else:
            if open_dict.get(i):
                open_data[i] = open_dict.get(i)
    _image = image_db.get(db=db, id=request_data.id)
    image_actives.openstack_update_image(_image.image_uuid, **open_data)
    data = image_db.update_one(db=db, db_obj=_image, obj_in=request_data)
    return respon_200(data=data, msg='修改成功')


# net_router
@net_router.post("/net/list", dependencies=[Depends(check_permission(["vms:net:list"]))], summary="网络列表")
async def net_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = net_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in data['dataList']:
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/net/add", dependencies=[Depends(check_permission(["vms:net:add"]))], summary="网络添加")
async def net_add(request_data: OpenstackNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    # print(jsonable_encoder(request_data))
    net_data = {
        'name': request_data.name,
        'admin_state_up': True,
        'provider_network_type': request_data.provider_network_type,
        'provider_physical_network': request_data.provider_physical_network,
        'provider_segmentation_id': request_data.provider_segmentation_id,
        'shared': request_data.is_shared}
    if request_data.provider_network_type == 'flat':
        del net_data['provider_segmentation_id']
    network = network_active.openstack_add_net(**net_data)
    request_data.net_uuid = network.id
    _net = net_db.create_one(db=db, obj_in=request_data)

    if request_data.is_subnet and request_data.subnet_name and request_data.subnet_ipversion and request_data.subnet_mask:
        dhcp_pool = []
        if not request_data.subnet_gateway:
            request_data.subnet_gateway = None
        if request_data.subnet_pools:
            dhcp_sql = request_data.subnet_pools.replace('\n', '\\n')
            for i in request_data.subnet_pools.split('\n'):
                dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
        else:
            dhcp_sql = None
        if request_data.subnet_dns:
            subnet_dns = request_data.subnet_dns.split('\n')
            dns_sql = request_data.subnet_dns.replace('\n', '\\n')
        else:
            subnet_dns = None
            dns_sql = None
        if request_data.subnet_is_pools:
            subbet_data = {
                'network_id': network.id,
                'name': request_data.subnet_name,
                'cidr': request_data.subnet_mask,
                'ip_version': request_data.subnet_ipversion[-1],
                'gateway_ip': request_data.subnet_gateway,
                'enable_dhcp': request_data.subnet_is_pools,
                'dns_nameservers': subnet_dns,
                'allocation_pools': dhcp_pool
            }
        else:
            subbet_data = {
                'network_id': network.id,
                'name': request_data.subnet_name,
                'cidr': request_data.subnet_mask,
                'ip_version': request_data.subnet_ipversion[-1],
                'gateway_ip': request_data.subnet_gateway,
                'enable_dhcp': request_data.subnet_is_pools
            }
        try:
            subnet = opensdk.conn.network.create_subnet(**subbet_data)
        except:
            # opensdk.conn.network.delete_network(network.id)
            raise HTTPException(status_code=ExceptionStatus.CODE_4101_EXCE['code'], detail=ExceptionStatus.CODE_4101_EXCE['msg'])

        if request_data.is_subnet:
            subnet_data = {
                'name': request_data.subnet_name, 'dns_nameservers': dns_sql, 'network_id': network.id,
                'gateway_ip': request_data.subnet_gateway, 'ip_version': request_data.subnet_ipversion,
                'allocation_pools': dhcp_sql, 'cidr': request_data.subnet_mask,
                'is_dhcp_enabled': request_data.subnet_is_pools, 'is_gateway_enabled': request_data.subnet_is_gateway,
                'net_id': _net.id, 'user_id': request_data.user_id, 'subnet_uuid': subnet.id, 'create_time': request_data.create_time,
                'status': request_data.status}
            _subnet = subnet_db.create_one(db=db, obj_in=subnet_data)
    return respon_200(data=_net)


@net_router.post("/net/delete", dependencies=[Depends(check_permission(["vms:net:delete"]))], summary="网络删除")
async def net_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    if request_data.ids:
        for i in request_data.ids:
            _net = net_db.get(db=db, id=int(i))
            network_active.openstack_delete_net(_net.net_uuid)
            data = net_db.remove(db=db, id=int(i))
    return respon_200(data="")


@net_router.post("/net/info", dependencies=[Depends(check_permission(["vms:net:info"]))], summary="网络详情")
async def net_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = net_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@net_router.post("/net/update", dependencies=[Depends(check_permission(["vms:net:update"]))], summary="网络更新")
async def net_update(request_data: OpenstackNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    _net = net_db.get(db=db, id=request_data.id)
    print(jsonable_encoder(request_data))
    network = opensdk.conn.network.get_network(_net.net_uuid)
    network.name = request_data.name
    network.shared = request_data.is_shared
    network.provider_network_type = request_data.provider_network_type
    network.provider_physical_network = request_data.provider_physical_network
    network.provider_segmentation_id = request_data.provider_segmentation_id
    opensdk.conn.network.update_network(network)
    data = net_db.update_one(db=db, db_obj=_net, obj_in=request_data)
    return respon_200(data=data)


@net_router.post("/subnet/list", dependencies=[Depends(check_permission(["vms:subnet:list"]))], summary="子网网络列表")
async def subnet_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    filters = {}
    if request_data.net_uuid:
        filters['network_id'] = request_data.net_uuid
    data = subnet_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        # if i.allocation_pools:
        #     i.allocation_pools = i.allocation_pools.split('\n')
        # if i.dns_nameservers:
        #     i.dns_nameservers = i.dns_nameservers.split('\n')
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/subnet/add", dependencies=[Depends(check_permission(["vms:subnet:add"]))], summary="子网网络添加")
async def subnet_add(request_data: OpenstackSubNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    dhcp_pool = []
    dhcp_pool_sql = ''
    _net = net_db.get_filter(db=db, filters={'net_uuid': request_data.network_id})
    if not request_data.gateway_ip:
        request_data.gateway_ip = None
    if request_data.is_dhcp_enabled:
        dhcp_pool_sql = request_data.allocation_pools.replace('\n', '\\n')
        for i in request_data.allocation_pools.split('\n'):
            dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})

    if request_data.dns_nameservers:
        subnet_dns = request_data.dns_nameservers.split('\n')
        dns_sql = request_data.dns_nameservers.replace('\n', '\\n')
    else:
        dns_sql = None
        subnet_dns = None
    if request_data.subnet_is_pools:
        subbet_data = {
            'network_id': request_data.network_id,
            'name': request_data.name,
            'cidr': request_data.cidr,
            'ip_version': request_data.ip_version[-1],
            'gateway_ip': request_data.gateway_ip,
            'enable_dhcp': request_data.is_dhcp_enabled,
            'dns_nameservers': subnet_dns,
            'allocation_pools': dhcp_pool
        }
    else:
        subbet_data = {
            'network_id': request_data.network_id,
            'name': request_data.name,
            'cidr': request_data.cidr,
            'ip_version': request_data.ip_version[-1],
            'gateway_ip': request_data.gateway_ip,
            'enable_dhcp': request_data.is_dhcp_enabled
        }
    subnet = opensdk.conn.network.create_subnet(**subbet_data)
    subnetdata = {
        'name': request_data.name, 'dns_nameservers': dns_sql, 'network_id': request_data.network_id,
        'gateway_ip': request_data.gateway_ip, 'ip_version': request_data.ip_version[-1],
        'allocation_pools': dhcp_pool_sql, 'cidr': request_data.cidr,
        'is_dhcp_enabled': request_data.is_dhcp_enabled, 'is_gateway_enabled': request_data.is_gateway_enabled,
        'net_id': _net.id, 'user_id': request_data.user_id, 'subnet_uuid': subnet.id, 'create_time': request_data.create_time,
        'status': request_data.status}
    _subnet = subnet_db.create_one(db=db, obj_in=subnetdata)
    return respon_200(data=_subnet)


@net_router.post("/subnet/delete", dependencies=[Depends(check_permission(["vms:subnet:delete"]))], summary="子网络删除")
async def subnet_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    if request_data.ids:
        for i in request_data.ids:
            _net = subnet_db.get(db=db, id=int(i))
            sub_network_active.openstack_delete_subnet(_net.subnet_uuid)
            data = subnet_db.remove(db=db, id=int(i))
    return respon_200(data="")


@net_router.post("/subnet/update", dependencies=[Depends(check_permission(["vms:sunet:update"]))], summary="子网络更新")
async def net_update(request_data: OpenstackSubNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    dhcp_pool = []
    if not request_data.is_gateway_enabled:
        request_data.gateway_ip = None
    if not request_data.is_dhcp_enabled:
        request_data.dns_nameservers = None
        request_data.allocation_pools = None
    if request_data.allocation_pools and ',' in request_data.allocation_pools:
        for i in request_data.allocation_pools.split('\\n'):
            dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
    else:
        raise HTTPException(status_code=4045, detail='DHCP地址格式错误')
    if request_data.dns_nameservers:
        subnet_dns = request_data.dns_nameservers.split('\\n')
    else:
        subnet_dns = None
    _net = subnet_db.get(db=db, id=request_data.id)
    network = opensdk.conn.network.get_subnet(_net.subnet_uuid)
    network.gateway_ip = request_data.gateway_ip
    network.name = request_data.name
    network.enable_dhcp = request_data.is_dhcp_enabled
    network.allocation_pools = dhcp_pool
    network.dns_nameservers = subnet_dns
    sub_network_active.openstack_update_subnet(network)
    data = net_db.update_one(db=db, db_obj=_net, obj_in=request_data)
    return respon_200(data=data)


@net_router.post("/netport/list", dependencies=[Depends(check_permission(["vms:netport:list"]))], summary="网络端口列表")
async def netport_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    if request_data.net_uuid:
        filters['network_id'] = request_data.net_uuid
    data = network_port_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        if not i.device_owner:
            i.device_owner = "分离"
    return respon_200(data=data)


@net_router.post("/netport/add", dependencies=[Depends(check_permission(["vms:netport:add"]))], summary="网络端口列表")
async def netport_add(request_data: OpenstackNetPortCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    _data = {
        "name": request_data.name,
        "network_id": request_data.network_id,
    }
    if request_data.mac_address:
        _data['mac_address'] = request_data.mac_address
    if request_data.port_type == 'ip':
        _data['fixed_ips'] = [{'ip_address': request_data.ip}]
    elif request_data.port_type == 'sub_net':
        _data['fixed_ips'] = [{'subnet_id': request_data.subnet_uuid}]
    _port = netport_active.openstack_add_netport(**_data)
    request_data.ip = _port.fixed_ips[0]['ip_address']
    request_data.mac_address = _port.mac_address
    request_data.subnet_uuid = _port.fixed_ips[0]['subnet_id']
    request_data.status = _port.status
    request_data.port_uuid = _port.id
    data = network_port_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@net_router.post("/netport/delete", dependencies=[Depends(check_permission(["vms:netport:delete"]))], summary="网络端口删除")
async def netport_add(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    if request_data.ids:
        for i in request_data.ids:
            _net = network_port_db.get(db=db, id=int(i))
            OpenstackActive.openstack_delete_netport(_net.port_uuid, is_except=False)
            data = network_port_db.remove(db=db, id=int(i))
    return respon_200(data="")


@net_router.post("/netport/update", dependencies=[Depends(check_permission(["vms:netport:update"]))], summary="网络端口更新")
async def netport_update(request_data: OpenstackNetPortUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    _port = network_port_db.get(db=db, id=request_data.id)
    network_port = opensdk.conn.network.get_port(_port.port_uuid)
    network_port.name = request_data.name
    OpenstackActive.openstack_update_netport(network_port)
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in=request_data)
    return respon_200(data=data)


@net_router.post("/netport/attach", dependencies=[Depends(check_permission(["vms:netport:attach"]))], summary="网络端口挂载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    _port = network_port_db.get(db=db, id=request_data.id)
    ret = OpenstackActive.openstack_interface_attach(instance_id=request_data.instance_uuid, port_id=request_data.port_uuid)
    if ret.status_code != 200:
        raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail="关联失败")
    network_port = OpenstackActive.openstack_netport_list(request_data.port_uuid)
    update_data = {'device_id': request_data.instance_uuid, 'instance_uuid': request_data.instance_uuid,
                   'status': 'ACTIVE',
                   'device_owner': network_port.device_owner, 'binding_host_id': network_port.binding_host_id}
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in=update_data)
    return respon_200(data=data)


@net_router.post("/netport/detach", dependencies=[Depends(check_permission(["vms:netport:detach"]))], summary="网络端口卸载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    _port = network_port_db.get(db=db, id=request_data.id)
    ret = opensdk.interfacedetach(request_data.instance_uuid, _port.port_uuid)
    print(ret.status_code)
    network_port = OpenstackActive.openstack_netport_list(_port.port_uuid)
    update_data = {'device_id': '', 'status': 'DOWN', 'device_owner': '', 'binding_host_id': '', "instance_uuid": ''}
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in=update_data)
    return respon_200(data=data)


# volume_router
@volume_router.post("/volume/list", dependencies=[Depends(check_permission(["vms:volume:list"]))], summary="卷列表")
async def volume_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    # opensdk.cinder_activate()
    data = volume_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    for i in data['dataList']:
        i.username = ''
        i.instance_ip = []
        i.instance = {}
        _user = users_db.get_one(db=db, id=i.user_id)
        if _user:
            i.username = _user.user_name
        _instance = instance_db.get_filter(db=db, filters={'instance_uuid': i.instance_uuid})
        if _instance:
            i.instance_ip = json.loads(_instance.instance_ip)
            i.instance = _instance
    return respon_200(data=data)


@volume_router.post("/volume/add", dependencies=[Depends(check_permission(["vms:volume:add"]))], summary="卷添加")
async def volume_add(request_data: OpenstackVolumeCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    for v in request_data.dataDisk:
        # "volume_type": 'ceph'
        vol = {
            "name": v.get('volume_name'),
            "size": v.get('size')
        }
        volume = volume_actives.add(**vol)
        request_data.user_id = _user.id
        request_data.volume_uuid = volume.id
        request_data.volume_name = v.get('volume_name')
        request_data.size = v.get('size')
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        db_obj = volume_db.create_one(db=db, obj_in=request_data)
        background_thread = run_in_background(wait_volume_status, args=(opensdk, volume, db, jsonable_encoder(db_obj), 'available', 'add'))
    return respon_200(data='')


@volume_router.post("/volume/attachment", dependencies=[Depends(check_permission(["vms:volume:attach"]))], summary="卷挂载")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume_actives.create_attachment(instance_uuid=request_data.instance_uuid, volume_uuid=volume_uuid)
    db_obj = volume_db.update_one(db=db, obj_in={'status': 'reserved'}, db_obj=db_vol)
    run_in_background(wait_volume_status, args=(opensdk, volume_uuid, db, jsonable_encoder(db_obj), 'in-use'))
    return respon_200(data=db_obj)


@volume_router.post("/volume/detach", dependencies=[Depends(check_permission(["vms:volume:detach"]))], summary="卷分离")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume_actives.delete_attachment(
        volume=request_data.volume_uuid,
        server=db_vol.instance_uuid
    )
    db_obj = volume_db.update_one(db=db, obj_in={'status': 'detaching'}, db_obj=db_vol)
    run_in_background(wait_volume_status, args=(opensdk, request_data.volume_uuid, db, db_obj, 'available'))
    return respon_200(data='db_obj')


@volume_router.post("/volume/resize", dependencies=[Depends(check_permission(["vms:volume:resize"]))], summary="卷扩容")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume = volume_actives.resize(volume_uuid=volume_uuid, size=request_data.new_size)
    volume_db.update_one(db=db, db_obj=db_vol, obj_in={'size': request_data.new_size})
    run_in_background(wait_volume_status, args=(opensdk, volume, db, db_vol, 'available'))
    return respon_200(data='db_obj')


@volume_router.post("/volume/snapshot/add", dependencies=[Depends(check_permission(["vms:volume:addsnapshot"]))], summary="卷快照")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume = volume_actives.create_snapshot(volume_id=volume_uuid, name=request_data.snapshot_name)
    return respon_200(data='db_obj')


@volume_router.post("/volume/delete", dependencies=[Depends(check_permission(["vms:volume:delete"]))], summary="卷删除")
async def volume_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _vol = volume_db.get(db=db, id=int(i))
        if volume_actives.get_one(_vol.volume_uuid) is None:
            volume_db.remove(db=db, id=int(i))
            return respon_200(data='')
        if _vol.status == 'in-use':
            return respon_2000(data='', code=4044, msg='卷正在使用中无法删除')
        volume_db.update_one(db=db, db_obj=_vol, obj_in={'status': 'deleting'})
        if _vol.volume_uuid:
            volume_actives.delete(_vol.volume_uuid)
            run_in_background(wait_volume_status, args=(opensdk, _vol.volume_uuid, db, jsonable_encoder(_vol), 'deleted', 'delete'))
        else:
            data = volume_db.remove(db=db, id=int(i))
    return respon_200(data='')


@volume_router.post("/volume/info", dependencies=[Depends(check_permission(["vms:volume:info"]))], summary="卷详情")
async def permission_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = volume_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@volume_router.post("/volume/update", summary="卷更新")
async def volume_update(request_data: OpenstackVolumeUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.dataDisk:
        volume_obj = volume_db.get(db=db, id=i['uniqueId'])
        volume_actives.renma(volume_uuid=volume_obj.volume_uuid, name=i['volume_name'])
        data = volume_db.update_one(db=db, db_obj=volume_obj, obj_in={'volume_name': i['volume_name']})
    return respon_200(data='')


# host_router
@host_router.post("/host/list", dependencies=[Depends(check_permission(["vms:host:list"]))], summary="主机列表")
async def host_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = host_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@host_router.post("/host/add", dependencies=[Depends(check_permission(["vms:host:add"]))], summary="主机添加")
async def host_add(request_data: OpenstackHostCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    data = host_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@host_router.post("/host/delete", dependencies=[Depends(check_permission(["vms:host:delete"]))], summary="主机删除")
async def host_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        data = host_db.remove(db=db, id=int(i))
    return respon_200(data="data")


@host_router.post("/host/info", dependencies=[Depends(check_permission(["vms:host:info"]))], summary="主机详情")
async def host_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = host_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@host_router.post("/host/update", dependencies=[Depends(check_permission(["vms:host:update"]))], summary="主机更新")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    data = host_db.update_one(db=db, db_obj=host_obj, obj_in=request_data)
    return respon_200(data=data)


# flavor_router
@flavor_router.post("/flavor/list", dependencies=[Depends(check_permission(["vms:flavor:list"]))], summary="类型列表")
async def flavor_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = flavor_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@flavor_router.post("/flavor/add", dependencies=[Depends(check_permission(["vms:flavor:add"]))], summary="类型添加")
async def flavor_add(request_data: OpenstackFlavorCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    _flavor = flavor_db.get_filter(db=db, filters={'ram': request_data.ram, 'vcpus': request_data.vcpus, 'disk': request_data.disk})
    if _flavor:
        raise HTTPException(status_code=ExceptionStatus.CODE_4301_EXCE['code'], detail=ExceptionStatus.CODE_4301_EXCE['msg'])
    flavor_data = {
        "name": uuid.uuid1().hex,
        'ram': request_data.ram * 1024,
        'vcpus': request_data.vcpus,
        'disk': request_data.disk
    }
    flavor = OpenstackActive.openstack_add_flavor(**flavor_data)
    request_data.flavor_uuid = flavor.id
    request_data.status = "ACTIVE"
    request_data.create_time = int(time.time())
    data = flavor_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@flavor_router.post("/flavor/delete", dependencies=[Depends(check_permission(["vms:flavor:delete"]))], summary="类型删除")
async def flavor_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    for i in request_data.ids:
        _flavor = flavor_db.get(db=db, id=int(i))
        OpenstackActive.openstack_delete_flavor(_flavor.flavor_uuid, is_except=False)
        data = flavor_db.remove(db=db, id=int(i))
    return respon_200(data='')


@flavor_router.post("/flavor/info", dependencies=[Depends(check_permission(["vms:flavor:info"]))], summary="类型详情")
async def flavor_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = flavor_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@flavor_router.post("/flavor/update", dependencies=[Depends(check_permission(["vms:flavor:update"]))], summary="类型更新")
async def flavor_update(request_data: OpenstackFlavorUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    _flavor = flavor_db.get(db=db, id=request_data.id)
    data = flavor_db.update_one(db=db, db_obj=_flavor, obj_in=request_data)
    return respon_200(data=data)


# cloud_cluster
@resource_router.post("/cloud/list", dependencies=[Depends(check_permission(["vms:cloud:list"]))], summary="云账号列表")
async def resource_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cluster_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@resource_router.post("/cloud/add", dependencies=[Depends(check_permission(["vms:cloud:add"]))], summary="云账号添加")
async def cluster_add(request_data: ClusterCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cluster_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@resource_router.post("/cloud/delete", dependencies=[Depends(check_permission(["vms:cloud:delete"]))], summary="云账号删除")
async def cluster_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cluster_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/cloud/info", dependencies=[Depends(check_permission(["vms:cloud:info"]))], summary="云账号详情")
async def cluster_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cluster_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/cloud/update", dependencies=[Depends(check_permission(["vms:cloud:update"]))], summary="云账号更新")
async def cluster_update(request_data: ClusterUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_obj = cluster_db.get(db=db, id=request_data.id)
    data = cluster_db.update_one(db=db, db_obj=cloud_obj, obj_in=request_data)
    return respon_200(data=data)


# safe group
@safe_router.post("/safe/group/list", dependencies=[Depends(check_permission(["vms:group:list"]))], summary="安全组列表")
async def safe_group_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@safe_router.post("/safe/group/add", dependencies=[Depends(check_permission(["vms:group:add"]))], summary="安全组添加")
async def safe_group_add(request_data: OpenstackGroupCreate, db=Depends(get_db)):
    data = safe_group_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/safe/group/delete", dependencies=[Depends(check_permission(["vms:group:delete"]))], summary="安全组删除")
async def safe_group_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/group/info", dependencies=[Depends(check_permission(["vms:group:info"]))], summary="安全组详情")
async def safe_group_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/group/update", dependencies=[Depends(check_permission(["vms:group:update"]))], summary="安全组更新")
async def safe_group_update(request_data: OpenstackGroupUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    group_obj = safe_group_db.get(db=db, id=request_data.id)
    data = safe_group_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


# safe group rule
@safe_router.post("/safe/rule/list", dependencies=[Depends(check_permission(["network:rule:list"]))], summary="安全组规则列表")
async def safe_group_rule_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_rule_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    for i in data['dataList']:
        i.username = ''
        _user = users_db.get_one(db=db, id=i.user_id)
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@safe_router.post("/safe/rule/add", dependencies=[Depends(check_permission(["network:rule:add"]))], summary="安全组规则添加")
async def safe_group_rule_add(request_data: OpenstackGroupRuleCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    group = safe_group_db.get_filter(db=db, filters={'name': 'default'})
    if not request_data.port_range_max:
        request_data.port_range_max = request_data.port_range_min
    if request_data.remote_group_id == "default":
        request_data.remote_group_id = group.group_uuid
    else:
        if not request_data.remote_ip_prefix:
            if request_data.ethertype == "ipv4":
                request_data.remote_ip_prefix = '0.0.0.0/0'
            if request_data.ethertype == "ipv6":
                request_data.remote_ip_prefix = '::/0'

    request_data.security_group_id = group.group_uuid
    _rule = OpenstackActive.openstack_create_security_group_rule(request_data)
    request_data.rule_uuid = _rule.id
    data = safe_group_rule_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/safe/rule/delete", dependencies=[Depends(check_permission(["network:rule:delete"]))], summary="安全组规则删除")
async def safe_group_rule_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _rule = safe_group_rule_db.get(db=db, id=int(i))
        OpenstackActive.openstack_delete_security_group_rule(_rule.rule_uuid)
        data = safe_group_rule_db.remove(db=db, id=int(i))
    return respon_200(data='')


@safe_router.post("/safe/rule/info", dependencies=[Depends(check_permission(["network:rule:info"]))], summary="安全组规则详情")
async def safe_group_rule_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_rule_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/rule/update", dependencies=[Depends(check_permission(["network:rule:update"]))], summary="安全组规则更新")
async def safe_group_rule_update(request_data: OpenstackGroupRuleUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    group_obj = safe_group_rule_db.get(db=db, id=request_data.id)
    data = safe_group_rule_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


# safe group nat
@safe_router.post("/safe/nat/list", dependencies=[Depends(check_permission(["network:nat:list"]))], summary="网络转发列表")
async def safe_nat_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = network_nat_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@safe_router.post("/safe/nat/add", dependencies=[Depends(check_permission(["network:nat:add"]))], summary="网络转发添加")
async def safe_nat_add(request_data: OpenstackNatCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    data = network_nat_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/safe/nat/delete", dependencies=[Depends(check_permission(["network:nat:delete"]))], summary="网络转发删除")
async def safe_nat_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        data = network_nat_db.remove(db=db, id=int(i))
    return respon_200(data='')


@safe_router.post("/safe/nat/info", dependencies=[Depends(check_permission(["network:nat:info"]))], summary="网络转发详情")
async def safe_nat_info(request_data: DataInfo, db=Depends(get_db)):
    data = network_nat_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/nat/update", dependencies=[Depends(check_permission(["network:nat:update"]))], summary="网络转发更新")
async def safe_nat_update(request_data: OpenstackNatUpdate, db=Depends(get_db)):
    group_obj = network_nat_db.get(db=db, id=request_data.id)
    data = network_nat_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/cloud/user/static", summary="资源统计")
async def cloud_user_info(request_data: OpenstackNatUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    """
    :param request_data:
    :param db:
    :return:
    虚拟机总数据量
    """
    data = {
        "vms_count": 10,
    }
    return respon_200(data=data)


# resource_router
@resource_router.post("/resource/list", summary="资源列表", dependencies=[Depends(check_permission(["vms:resource:list"]))])
async def resource_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = resource_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@resource_router.post("/resource/add", summary="资源添加", dependencies=[Depends(check_permission(["vms:resource:add"]))])
async def resource_add(request_data: OpenstackResourcesCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    data = resource_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@resource_router.post("/resource/delete", summary="资源删除", dependencies=[Depends(check_permission(["vms:resource:delete"]))])
async def resource_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    data = resource_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/resource/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:resource:info"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = resource_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/resource/update", summary="资源更新", dependencies=[Depends(check_permission(["vms:resource:update"]))])
async def resource_update(request_data: OpenstackResourcesUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data.resource))
    res = resource_db.get_filter(db=db, filters={'user_id': request_data.id})
    request_data.user_id = request_data.id
    if request_data.resource:
        request_data.resource.user_id = request_data.id
        update_data = request_data.resource
    else:
        update_data = request_data
    if res:
        data = resource_db.update_one(db=db, db_obj=res, obj_in=update_data)
    else:
        data = resource_db.create_one(db=db, obj_in=update_data)
    return respon_200(data=data)


@resource_router.post("/home/info", summary="资源详情")
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    instance_number = instance_db.get_count(db=db, filters={'user_id': _user.id})
    resource = resource_db.get_filter(db=db, filters={'user_id': _user.id})
    host_number = host_db.get_count(db=db)
    image_number = image_db.get_count(db=db, filters={'user_id': _user.id})
    network_number = net_db.get_count(db=db, filters={'user_id': _user.id})
    volume_number = volume_db.get_count(db=db, filters={'user_id': _user.id})
    data_info = [
        {
            "desc": '云账号',
            "num": 1
        },
        {
            "desc": '云主机',
            "num": instance_number
        },
        {
            "desc": '磁盘',
            "num": volume_number
        },
        {
            "desc": '宿主机',
            "num": host_number
        },
        {
            "desc": '网络',
            "num": network_number
        }, {
            "desc": '镜像',
            "num": image_number
        }
    ]
    data_new = {'data_info': data_info, 'resource': jsonable_encoder(resource)}
    return respon_2000(data=data_new)


@instance_router.post("/rsync/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:resource:info"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    allsync()
    return respon_200(data='')


@instance_router.post('/image/file/upload', summary="镜像文件上传")
async def file_upload_image(title: str = Form(None), file: UploadFile = Form(...)):
    _uuid = uuid.uuid1().hex
    file_dir = settings.IMAGE_PATH
    cont = await file.read()
    print('00000')
    with open(os.path.join('/tmp', _uuid + '.img'), 'wb') as f:
        f.write(cont)
    return respon_2000(data={'file_path': os.path.join('/tmp', _uuid + '.img')})
