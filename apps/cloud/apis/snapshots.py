###
import time, json, os
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from ..cruds.instance import snapshots_db, volume_db
from ..schemas.schemas import PageList, DataDelete
from apps.common.depends import check_permission, get_active_user, get_user_filters, filter_user_role
from apps.user.crud import users_db

snapshot_router = APIRouter(tags=['snapshot'])


@snapshot_router.post("/snapshot/list", dependencies=[Depends(check_permission(["vms:snapshot:list"]))], summary="卷快照列表")
async def snapshot_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    filters = filters
    data = snapshots_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    for i in data["dataList"]:
        i.volume_name = '-'
        i.username = '-'
        volume = volume_db.get_filter(db=db, filters={'volume_uuid': i.volume_uuid})
        if volume:
            if volume.volume_name:
                i.volume_name = volume.volume_name
            else:
                i.volume_name = 'os_disk'
        user = users_db.get_one(db=db, id=i.user_id)
        if user:
            i.username = user.user_name
    return respon_200(data=data)


@snapshot_router.post("/snapshot/add", dependencies=[Depends(check_permission(["vms:snapshot:add"]))], summary="卷快照列表")
async def snapshot_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = snapshots_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@snapshot_router.post("/snapshot/delete", dependencies=[Depends(check_permission(["vms:snapshot:delete"]))], summary="卷快照列表")
async def snapshot_list(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data='')
