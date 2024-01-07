###
import time, json, os
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from ..crud import snapshots_db, volume_db
from ..schemas import PageList, DataInfo, DataDelete, VolumeActive, OpenstackVolumeCreate, OpenstackVolumeUpdate
from apps.common.depends import check_permission, get_active_user, get_user_filters, filter_user_role

snapshot_router = APIRouter(tags=['snapshot'])


@snapshot_router.post("/snapshot/list", dependencies=[Depends(check_permission(["vms:snapshot:list"]))], summary="卷快照列表")
async def snapshot_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    filters = filters
    data = snapshots_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    return respon_200(data=data)


@snapshot_router.post("/snapshot/add", dependencies=[Depends(check_permission(["vms:snapshot:list"]))], summary="卷快照列表")
async def snapshot_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = snapshots_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@snapshot_router.post("/snapshot/delete", dependencies=[Depends(check_permission(["vms:snapshot:list"]))], summary="卷快照列表")
async def snapshot_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = snapshots_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)
