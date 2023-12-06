# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  instance.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import time, json
import base64
from rich import print
from starlette.requests import Request
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends

from db.database import get_db
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000

from ..crud import instance_db, image_db, net_db, volume_db, host_db, flavor_db, network_port_db, resource_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackInstanceCreate, OpenstackInstanceUpdate, InstanceOsActive
from ..openstakapis import get_openstacksdk
from apps.openstack.tools.libs import check_flavor
from apps.openstack.active.active_wait import wait_instance_create, wait_instance_status, wait_image_status
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.user.crud import users_db
from apps.sys.crud import syslog_db
from apps.openstack.active.instance import instance_active
from apps.openstack.rsync.image_sync import image_sync
from apps.openstack.depends import check_resorce

instance_router = APIRouter(tags=['instance'])


@instance_router.post("/instance/list", dependencies=[Depends(check_permission(["vms:instance:list"]))], summary="云主机列表")
async def instance_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    filters_exp = []
    if not _user.is_superman and _user.user_name != "cloud":
        filters['user_id'] = _user.id
    if request_data.instance_uuid:
        filters['instance_uuid'] = request_data.instance_uuid
    if request_data.name:
        filters['name'] = request_data.name
    if request_data.ip:
        filters_exp.append({'name': 'instance_ip', 'exp': 'like', 'value': request_data.ip})
    data = instance_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id', filters=filters, filters_exp=filters_exp)
    for i in data['dataList']:
        user_obj = users_db.get_one(db=db, id=i.user_id)
        _image = image_db.get_filter(db=db, filters={'image_uuid': i.image_id})
        _host = host_db.get_filter(db=db, filters={'host_uuid': i.compute_host})
        _prot = network_port_db.get_filter_all(db=db, filters={'device_id': i.instance_uuid})
        # _flavor_uuid=''
        i.compute_host = '-'
        i.image_name = '-'
        i.user_name = '-'

        if _host:
            i.compute_host = _host.name
        if user_obj:
            i.user_name = user_obj.user_name
        i.ip = []
        try:
            for pp in _prot:
                for port in json.loads(pp.fixed_ips):
                    i.ip.append(port['ip_address'])
            i.ip = list(set(i.ip))
        except:
            pass
        if _image:
            i.image_name = _image.name

    return respon_200(data=data)


@instance_router.post("/instance/add", dependencies=[Depends(check_permission(["vms:instance:add"]))], summary="云主机添加")
async def instance_add(request_data: OpenstackInstanceCreate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    # print(jsonable_encoder(request_data))
    # 类型
    if not check_resorce(db=db, _user=_user):
        return respon_2000(data='', code=4119, msg='分配资源不足,请联系管理员')
    opensdk = get_openstacksdk(db=db)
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
            "metadata": {'hostname': i.get('hostname', f"cloud{index}")},
            "block_device_mapping_v2": [{
                "boot_index": "0",
                "uuid": image_uuid,
                "source_type": "image",
                "volume_size": flavor_data['disk'],
                "destination_type": "volume",
                "delete_on_termination": "true",
                "tag": "disk1",
            }]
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
        request_data.user_id = _user.id
        data = instance_db.create_one(db=db, obj_in=request_data)
        run_in_background(wait_instance_create, args=(opensdk, instance, db, jsonable_encoder(data), dataDisk, _user.id))
        insert_log(request, _user, {'type': '云主机管理', 'instance': instance.id, 'message': '云主机添加'})
        opensdk.close()
    return respon_200(data='')


@instance_router.post("/instance/delete", dependencies=[Depends(check_permission(["vms:instance:delete"]))], summary="云主机删除")
async def instance_delete(request_data: DataDelete, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=int(i))
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机删除'})
        opensdk.conn.compute.delete_server(server=_instance.instance_uuid)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={"status": 'DELETING'})
        run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "DELETED", 'DELETED'))
        volume_ = volume_db.get_list(db=db, page=0, filters={'instance_uuid': int(i)})
        volume_data = volume_['dataList']
        for v in volume_data:
            if v.is_bootable:
                volume_db.remove(db=db, id=v.id)
    return respon_200(data='')


@instance_router.post("/instance/info", dependencies=[Depends(check_permission(["vms:instance:info"]))], summary="云主机详情")
async def instance_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    # data = instance_db.get_one(db=db, id=request_data.id)
    print(jsonable_encoder(request_data))
    if not request_data.id:
        return respon_2000(data='')
    _instance = instance_db.get(db=db, id=request_data.id)
    log_list = []
    if _instance.instance_uuid:
        logs = syslog_db.get_data(db=db, filters={'instance': _instance.instance_uuid})
        log_list = jsonable_encoder(logs)
    if _instance.instance_ip:
        _instance.instance_ip = json.loads(_instance.instance_ip)
    instance_data = jsonable_encoder(_instance)
    if instance_data.get('networks_ids'):
        networks_ids = json.loads(instance_data.get('networks_ids'))
    else:
        networks_ids = []
    _network = net_db.get_list(db=db, filters_exp=[{'name': 'net_uuid', 'exp': 'contain', 'value': networks_ids}])
    _image = image_db.get_filter(db=db, filters={'image_uuid': _instance.image_id})
    if _image:
        image_data = jsonable_encoder(_image)
    else:
        image_data = {}
    _volume = volume_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _netport = network_port_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _flavor = flavor_db.get_filter(db=db, filters={'flavor_uuid': _instance.flavor_id})
    if _flavor:
        flavor_data = jsonable_encoder(_flavor)
    else:
        flavor_data = {}
    new_data = {'base_info': jsonable_encoder(_instance),
                'network': jsonable_encoder(_network['dataList']),
                'image': image_data, 'flavor': flavor_data,
                "volume": jsonable_encoder(_volume['dataList']),
                'netport': jsonable_encoder(_netport['dataList']),
                'logs': log_list}
    return respon_2000(data=new_data)


@instance_router.post("/instance/update", dependencies=[Depends(check_permission(["vms:instance:update"]))], summary="云主机更新")
async def instance_update(request_data: OpenstackInstanceUpdate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _instance = instance_db.get(db=db, id=request_data.id)
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机更新'})
    if request_data.name:
        instance_active.instance_rename(opensdk, name=request_data.name, instance_uuid=_instance.instance_uuid)
    data = instance_db.update_one(db=db, obj_in=request_data, db_obj=_instance)
    opensdk.close()
    return respon_200(data=data)


@instance_router.post("/instance/os/start", dependencies=[Depends(check_permission(["vms:instance:start"]))], summary="云主机操作(开机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机开机'})
        if _instance.status == "ACTIVE":
            return respon_2000(data='', msg='云主机已开机')
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STARTING"})
        instance = instance_active.instance_os_start(opensdk, instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
    opensdk.close()
    return respon_2000(data='', msg='开机执行成功')


@instance_router.post("/instance/os/stop", dependencies=[Depends(check_permission(["vms:instance:shutdown"]))], summary="云主机操作(关机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机关机'})
        if _instance.status == "SHUTOFF":
            return respon_2000(data='', msg='云主机已关机')
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STOPING"})
        instance = instance_active.instance_os_stop(opensdk, instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "SHUTOFF"))
    opensdk.close()
    return respon_2000(data='', msg='关机执行成功')


@instance_router.post("/instance/os/reboot_soft", dependencies=[Depends(check_permission(["vms:instance:softreboot"]))], summary="云主机操作(软重启)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "SOFT_REBOOT"})
        instance = instance_active.instance_os_reboot(opensdk, instance_uuid=_instance.instance_uuid, reboot_type="SOFT")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机软重启'})
    opensdk.close()
    return respon_2000(data='', msg='软重启执行成功')


@instance_router.post("/instance/os/reboot_hard", dependencies=[Depends(check_permission(["vms:instance:hardreboot"]))], summary="云主机操作(硬重启)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机软重启'})
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "HARD_REBOOT"})
        instance = instance_active.instance_os_reboot(opensdk, instance_uuid=_instance.instance_uuid, reboot_type="HARD")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
    opensdk.close()
    return respon_2000(data='', msg='硬重启执行成功')


@instance_router.post("/instance/os/snapshot_image", dependencies=[Depends(check_permission(["vms:instance:snapshot_image"]))], summary="创建快照")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _instance = instance_db.get(db=db, id=request_data.id)
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机创建快照'})
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'task_state': "image_uploading"})
    image = opensdk.conn.compute.create_server_image(server=_instance.instance_uuid, name=request_data.snapshot_name, wait=True)
    opensdk.close()
    if image:
        c_data = {'name': request_data.snapshot_name, 'image_uuid': image.id, 'image_type': 'snapshot', 'user_id': _user.id,
                  'size': int(image.min_disk) * 1024 * 1024 * 1024, 'status': image.status, 'hw_boot_menu': 1,
                  'image_soure': 'snapshot', 'visibility': 'private', 'disk_format': image.disk_format, 'os_type': image.os_type,
                  'os_distro': image.os_distro, 'os_version': image.os_version}
        image_db.create_one(db=db, obj_in=c_data)
    return respon_2000(data='')


@instance_router.post("/instance/resize", dependencies=[Depends(check_permission(["vms:instance:resize"]))], summary="实例变更")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _instance = instance_db.get(db=db, id=request_data.id)
    if _instance.flavor_id == request_data.flavor_uuid:
        return respon_2000(data='',code=4112,msg='不能选择相同的配置')
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '实例变更'})
    instance = instance_active.instance_resize(opensdk, flavor_uuid=request_data.flavor_uuid, instance_uuid=_instance.instance_uuid)
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'RESIZE', 'flavor_id': request_data.flavor_uuid})
    run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "VERIFY_RESIZE"))
    return respon_2000(data='')


@instance_router.post("/instance/rebuild", dependencies=[Depends(check_permission(["vms:instance:rebuild"]))], summary="实例重置")
async def instance_rebuild(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _instance = instance_db.get(db=db, id=request_data.id)
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '实例重置'})
    # ret = opensdk.rebulid_instance(instance_uuid,image_uuid)
    # print(ret)
    # instance = self.get_one(opensdk, instance_uuid)
    instance = instance_active.instance_rebuild(opensdk, instance_uuid=_instance.instance_uuid, image_uuid=request_data.image_id)
    instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'REBUILD'})
    run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "ACTIVE"))
    return respon_2000(data='')


@instance_router.post("/instance/vnc", dependencies=[Depends(check_permission(["vms:instance:vnc"]))], summary="云主机vnc")
async def instance_vnc(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    params = {
        "os-getVNCConsole": {
            "type": "novnc"
        }
    }
    _instance = instance_db.get(db=db, id=request_data.id)
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机vnc连接'})
    ret = opensdk.console_url(params=params, uuid=_instance.instance_uuid)
    opensdk.close()
    if ret.status_code == 200:
        return respon_2000(data={'url': ret.json()['console']['url'], 'name': _instance.name})
    else:
        return respon_200(code=4000, data='', msg='err')
