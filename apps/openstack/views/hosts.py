# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  hosts.py
@time   :  2023/8/14  10:48
@version:  1.0
@Desc   :  None
"""
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from ..crud import host_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackHostCreate, OpenstackHostUpdate
from apps.common.depends import check_permission, get_active_user, insert_log

host_router = APIRouter(tags=['host'])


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
