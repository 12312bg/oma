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
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import flavor_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackFlavorUpdate, OpenstackFlavorCreate
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.openstack.active.flavor import flavor_actives
from ..openstakapis import get_openstacksdk

flavor_router = APIRouter(tags=['flavor'])


# flavor_router
@flavor_router.post("/flavor/list", dependencies=[Depends(check_permission(["vms:flavor:list"]))], summary="类型列表")
async def flavor_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    if not _user.is_superman and _user.user_name != "cloud":
        filters['user_id'] = _user.id
    if request_data.name:
        filters['name'] = request_data.name
    data = flavor_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    return respon_200(data=data)


@flavor_router.post("/flavor/add", dependencies=[Depends(check_permission(["vms:flavor:add"]))], summary="类型添加")
async def flavor_add(request_data: OpenstackFlavorCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _flavor = flavor_db.get_filter(db=db, filters={'ram': request_data.ram, 'vcpus': request_data.vcpus, 'disk': request_data.disk, 'name': request_data.name})
    if _flavor:
        raise HTTPException(status_code=ExceptionStatus.CODE_4301_EXCE['code'], detail=ExceptionStatus.CODE_4301_EXCE['msg'])
    flavor_data = {
        "name": uuid.uuid1().hex,
        'ram': request_data.ram * 1024,
        'vcpus': request_data.vcpus,
        'disk': request_data.disk
    }
    flavor = flavor_actives.openstack_add_flavor(opensdk, **flavor_data)
    request_data.flavor_uuid = flavor.id
    request_data.status = "ACTIVE"
    request_data.create_time = int(time.time())
    request_data.user_id = _user.id
    data = flavor_db.create_one(db=db, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data)


@flavor_router.post("/flavor/delete", dependencies=[Depends(check_permission(["vms:flavor:delete"]))], summary="类型删除")
async def flavor_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _flavor = flavor_db.get(db=db, id=int(i))
        flavor_actives.openstack_delete_flavor(opensdk, _flavor.flavor_uuid, is_except=False)
        data = flavor_db.remove(db=db, id=int(i))
    opensdk.close()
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
