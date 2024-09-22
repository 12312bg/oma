# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  volumes.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import time, json, os
from rich import print
from fastapi.encoders import jsonable_encoder
from starlette.requests import Request
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from apps.common.depends import check_permission, get_active_user, get_user_filters
from ..cruds.instance import instance_db, volume_db, snapshots_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, VolumeActive, CloudVolumeCreate, CloudVolumeUpdate
from ..depends import check_resorce
from .. import users_db
from ..services.volume import cloud_volume_service
from .libs import get_username, get_cloud, get_instance

volume_router = APIRouter(tags=['volume'])


# volume_router
@volume_router.post("/volume/list", dependencies=[Depends(check_permission(["vms:volume:list"]))], summary="卷列表")
async def volume_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    # opensdk.cinder_activate()
    filters = filters
    if request_data.volume_name:
        filters['volume_name'] = request_data.volume_name
    if request_data.instance_uuid:
        filters['instance_uuid'] = request_data.instance_uuid
    data = volume_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    for i in data['dataList']:
        i.username = get_username(i.user_id, db)
        i.cloud_name = get_cloud(i.cloud_id, db).get('cloud_name')
        i.cloud_icon = get_cloud(i.cloud_id, db).get('cloud_icon')
        i.instance_ip = get_instance(i.instance_uuid, db).get('instance_ip')
        i.instance_name = get_instance(i.instance_uuid, db).get('instance_name')
        if not i.volume_name:
            i.volume_name = 'os_disk'
    return respon_200(data=data)


@volume_router.post("/volume/add", dependencies=[Depends(check_permission(["vms:volume:add"]))], summary="卷添加")
async def volume_add(request_data: CloudVolumeCreate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    if not check_resorce(db=db, _user=_user, type='volume'):
        return respon_2000(data='', code=4119, msg='分配资源不足,请联系管理员')
    cloud_volume_service.create(request_data, db, _user, request)
    return respon_200(data='')


@volume_router.post("/volume/attachment", dependencies=[Depends(check_permission(["vms:volume:attach"]))], summary="卷挂载")
async def volume_attachment(request_data: VolumeActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.attachment(request_data, db, _user, request)
    return respon_200(data='')


@volume_router.post("/volume/detach", dependencies=[Depends(check_permission(["vms:volume:detach"]))], summary="卷分离")
async def volume_attachment(request_data: VolumeActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.detach(request_data, db, _user, request)
    return respon_200(data='db_obj')


@volume_router.post("/volume/resize", dependencies=[Depends(check_permission(["vms:volume:resize"]))], summary="卷扩容")
async def volume_attachment(request_data: VolumeActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.resize(request_data, db, _user, request)
    return respon_200(data='db_obj')


@volume_router.post("/volume/snapshot/add", dependencies=[Depends(check_permission(["vms:volume:addsnapshot"]))], summary="卷快照")
async def volume_attachment(request_data: VolumeActive, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.snapshot_add(request_data, db, _user, request)
    return respon_200(data='db_obj')


@volume_router.post("/volume/delete", dependencies=[Depends(check_permission(["vms:volume:delete"]))], summary="卷删除")
async def volume_delete(request_data: DataDelete, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.delete(request_data, db, _user, request)
    return respon_200(data='')


@volume_router.post("/volume/info", dependencies=[Depends(check_permission(["vms:volume:info"]))], summary="卷详情")
async def permission_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = volume_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@volume_router.post("/volume/update", dependencies=[Depends(check_permission(["vms:volume:update"]))], summary="卷更新")
async def volume_update(request_data: CloudVolumeUpdate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_volume_service.update(request_data, db, _user, request)
    return respon_200(data='')
