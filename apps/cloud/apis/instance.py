# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  instance.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import time, json
from rich import print
from starlette.requests import Request
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, BackgroundTasks

from db.database import get_db
from apps.common.depends import insert_log
from utils.response import respon_200, respon_2000
from apps.common.depends import check_permission, get_active_user, get_user_filters
# v2
from ..services.instance import cloud_instance_service
# v2
from ..cruds.instance import instance_db, image_db, network_db, subnet_db, volume_db, host_db, flavor_db, network_port_db
from ..cruds.cloud import cloud_db, cloud_log_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, CloudInstanceCreate, CloudInstanceUpdate, InstanceOsActive
from .. import users_db

from ..depends import check_resorce
from .libs import get_cloud, get_username, get_image, get_host, get_instance_ip

instance_router = APIRouter(tags=['instance'])


@instance_router.post("/instance/list", dependencies=[Depends(check_permission(["cloud:instance:list"]))], summary="云主机列表")
async def instance_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    filters = filters
    filters_exp = []
    if request_data.instance_uuid:
        filters['instance_uuid'] = request_data.instance_uuid
    if request_data.name:
        filters['name'] = request_data.name
    if request_data.ip:
        filters_exp.append({'name': 'instance_ip', 'exp': 'like', 'value': request_data.ip})
    data = instance_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id', filters=filters, filters_exp=filters_exp)
    for i in data['dataList']:
        _cloud = get_cloud(i.cloud_id, db)
        i.user_name = get_username(i.user_id, db)
        i.cloud_name = _cloud.get('cloud_name')
        i.cloud_icon = _cloud.get('cloud_icon')
        i.cloud_type = _cloud.get('cloud_type')
        i.image_name = get_image(i.image_uuid, db).get('image_name')
        i.instance_host = get_host(i.host_uuid, db).get('host_name')
        i.instance_ip = get_instance_ip(i).get('instance_ip')

    return respon_200(data=data)


@instance_router.post("/instance/add", dependencies=[Depends(check_permission(["cloud:instance:add"]))], summary="云主机添加")
async def instance_add(request_data: CloudInstanceCreate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    if not check_resorce(db=db, _user=_user, type="instance"):
        return respon_2000(data='', code=4119, msg='分配资源不足,请联系管理员')
    else:
        cloud_obj = cloud_db.get(db=db, id=request_data.basic_setting.cloud_id)
        cloud_instance_service.create(cloud_obj=cloud_obj, request_data=jsonable_encoder(request_data), db=db, user=_user, request=request)
    return respon_200(data='')


@instance_router.post("/instance/delete", dependencies=[Depends(check_permission(["cloud:instance:delete"]))], summary="云主机删除")
async def instance_delete(request_data: DataDelete, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    cloud_instance_service.delete(request_data=request_data, db=db, user=_user, request=request)
    return respon_200(data='')


@instance_router.post("/instance/info", dependencies=[Depends(check_permission(["cloud:instance:info"]))], summary="云主机详情")
async def instance_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    if not request_data.id:
        return respon_2000(data='')
    _instance = instance_db.get(db=db, id=request_data.id)
    log_list = []
    # if _instance.instance_uuid:
    #     logs = cloud_log_db.get_data(db=db, filters={'instance': _instance.instance_uuid})
    #     log_list = jsonable_encoder(logs)
    if _instance.instance_ip:
        _instance.instance_ip = json.loads(_instance.instance_ip)
    instance_data = jsonable_encoder(_instance)
    if instance_data.get('networks_ids'):
        networks_ids = json.loads(instance_data.get('networks_ids'))
    else:
        networks_ids = []
    _network = network_db.get_list(db=db, filters_exp=[{'name': 'net_uuid', 'exp': 'contain', 'value': networks_ids}])
    _image = image_db.get_filter(db=db, filters={'image_uuid': _instance.image_uuid})
    if _image:
        image_data = jsonable_encoder(_image)
    else:
        image_data = {}
    _volume = volume_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _netport = network_port_db.get_list(db=db, filters={'instance_uuid': _instance.instance_uuid})
    _flavor = flavor_db.get_filter(db=db, filters={'flavor_uuid': _instance.flavor_uuid})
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


@instance_router.post("/instance/update", dependencies=[Depends(check_permission(["cloud:instance:update"]))], summary="云主机更新")
async def instance_update(request_data: CloudInstanceUpdate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_instance_service.update_name(request_data=request_data, db=db, user=_user, request=request)
    return respon_200(data='')


@instance_router.post("/instance/os/start", dependencies=[Depends(check_permission(["cloud:instance:start"]))], summary="云主机操作(开机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机开机'})
        if _instance.status == "ACTIVE":
            return respon_2000(data='', msg='云主机已开机')
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STARTING"})
        cloud_instance_service.os_start(cloud_obj, _instance, db)

    return respon_2000(data='', msg='开机执行成功')


@instance_router.post("/instance/os/stop", dependencies=[Depends(check_permission(["cloud:instance:shutdown"]))], summary="云主机操作(关机)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        _instance = instance_db.get(db=db, id=i)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机关机'})
        if _instance.status == "SHUTOFF":
            return respon_2000(data='', msg='云主机已关机')
        cloud_instance_service.os_shutdown(cloud_obj, _instance, db)
    return respon_2000(data='', msg='关机执行成功')


@instance_router.post("/instance/os/reboot_soft", dependencies=[Depends(check_permission(["cloud:instance:softreboot"]))], summary="云主机操作(软重启)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_instance_service.os_soft_reboot(request_data=request_data, db=db, user=_user, request=request)
    return respon_2000(data='', msg='软重启执行成功')


@instance_router.post("/instance/os/reboot_hard", dependencies=[Depends(check_permission(["cloud:instance:hardreboot"]))], summary="云主机操作(硬重启)")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_instance_service.os_hard_reboot(request_data=request_data, db=db, user=_user, request=request)
    return respon_2000(data='', msg='硬重启执行成功')


@instance_router.post("/instance/os/snapshot_image", dependencies=[Depends(check_permission(["cloud:instance:snapshot_image"]))], summary="创建快照")
async def instance_inf(background_tasks: BackgroundTasks, request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_instance_service.create_snapshot(request_data=request_data, db=db, user=_user, request=request, background_tasks=background_tasks)
    return respon_2000(data='')


@instance_router.post("/instance/resize", dependencies=[Depends(check_permission(["cloud:instance:resize"]))], summary="实例变更")
async def instance_inf(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
    if _instance.flavor_uuid == request_data.flavor_uuid:
        return respon_2000(data='', code=4112, msg='不能选择相同的配置')
    insert_log(request, _user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '实例变更'})
    cloud_instance_service.resize(cloud_obj, _instance, db, request_data.flavor_uuid)
    return respon_2000(data='')


@instance_router.post("/instance/rebuild", dependencies=[Depends(check_permission(["cloud:instance:rebuild"]))], summary="实例重置")
async def instance_rebuild(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_instance_service.rebuild(request_data=request_data, db=db, user=_user, request=request)
    return respon_2000(data='')


@instance_router.post("/instance/vnc", dependencies=[Depends(check_permission(["cloud:instance:vnc"]))], summary="云主机vnc")
async def instance_vnc(request_data: InstanceOsActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    _instance = instance_db.get(db=db, id=request_data.id)
    ret = cloud_instance_service.novnc(request_data=request_data, db=db, user=_user, request=request)
    if ret['code'] == 2000:
        return respon_2000(data={'url': ret['data'].json()['console']['url'], 'name': _instance.name})
    else:
        return respon_200(code=4000, data='', msg='err')
