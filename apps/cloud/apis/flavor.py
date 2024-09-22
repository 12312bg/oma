# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  flavor.py
@time   :  2023/8/14  10:48
@version:  1.0
@Desc   :  None
"""
import time
import uuid
from rich import print
from fastapi.encoders import jsonable_encoder
from starlette.requests import Request
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from apps.common.depends import check_permission, get_active_user, get_user_filters
from ..cruds.instance import flavor_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, CloudFlavorUpdate, CloudFlavorCreate

flavor_router = APIRouter(tags=['flavor'])
from .libs import get_instance_filter


# flavor_router
@flavor_router.post("/flavor/list", dependencies=[Depends(check_permission(["vms:flavor:list"]))], summary="类型列表")
async def flavor_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    if request_data.name:
        filters['name'] = request_data.name
    data = flavor_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    for i in data['dataList']:
        i.vms = get_instance_filter(filters={'flavor_uuid': i.flavor_uuid}, db=db, is_count=True)
        i.ram = i.ram / 1024
    return respon_200(data=data)


@flavor_router.post("/flavor/add", dependencies=[Depends(check_permission(["vms:flavor:add"]))], summary="类型添加")
async def flavor_add(request_data: CloudFlavorCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    _flavor = flavor_db.get_filter(db=db, filters={'ram': request_data.ram, 'vcpus': request_data.vcpus, 'disk': request_data.disk, 'name': request_data.name})
    if _flavor:
        raise HTTPException(status_code=ExceptionStatus.CODE_4301_EXCE['code'], detail=ExceptionStatus.CODE_4301_EXCE['msg'])
    request_data.ram = request_data.ram * 1024
    request_data.flavor_uuid = uuid.uuid1()
    request_data.status = "ACTIVE"
    request_data.create_time = int(time.time())
    request_data.user_id = _user.id
    data = flavor_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@flavor_router.post("/flavor/delete", dependencies=[Depends(check_permission(["vms:flavor:delete"]))], summary="类型删除")
async def flavor_delete(request_data: DataDelete, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        flavor_db.remove(db=db, id=int(i))
    return respon_200(data='')


@flavor_router.post("/flavor/info", dependencies=[Depends(check_permission(["vms:flavor:info"]))], summary="类型详情")
async def flavor_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = flavor_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@flavor_router.post("/flavor/update", dependencies=[Depends(check_permission(["vms:flavor:update"]))], summary="类型更新")
async def flavor_update(request_data: CloudFlavorUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    _flavor = flavor_db.get(db=db, id=request_data.id)
    data = flavor_db.update_one(db=db, db_obj=_flavor, obj_in=request_data)
    return respon_200(data=data)
