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
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db, get_dbs
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import instance_db, volume_db
from ..schemas import PageList, DataInfo, DataDelete, VolumeActive, OpenstackVolumeCreate, OpenstackVolumeUpdate
from ..openstakapis import get_openstacksdk
from apps.openstack.active.active_wait import wait_volume_status
from apps.common.depends import check_permission, get_active_user, insert_log,filter_user_role
from apps.user.crud import users_db
from apps.openstack.active.volume import volume_actives
from apps.openstack.depends import check_resorce

volume_router = APIRouter(tags=['volume'])


# volume_router
@volume_router.post("/volume/list", dependencies=[Depends(check_permission(["vms:volume:list"]))], summary="卷列表")
async def volume_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    # opensdk.cinder_activate()
    filters = {}
    if not _user.is_superman and _user.user_name != "cloud":
        filters['user_id'] = _user.id
    if request_data.volume_name:
        filters['volume_name'] = request_data.volume_name
    data = volume_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    for i in data['dataList']:
        i.username = '-'
        i.instance_ip = []
        i.instance = {}
        _user = users_db.get_one(db=db, id=i.user_id)
        if _user:
            i.username = _user.user_name
        try:
            _instance = instance_db.get_filter(db=db, filters={'instance_uuid': i.instance_uuid})
            i.instance_ip = json.loads(_instance.instance_ip)
            i.instance = _instance
        except Exception:
            pass
        if not i.volume_name:
            i.volume_name = 'os_disk'
    return respon_200(data=data)


@volume_router.post("/volume/add", dependencies=[Depends(check_permission(["vms:volume:add"]))], summary="卷添加")
async def volume_add(request_data: OpenstackVolumeCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    if not check_resorce(db=db, _user=_user):
        return respon_2000(data='', code=4119, msg='分配资源不足,请联系管理员')
    for v in request_data.dataDisk:
        # "volume_type": 'ceph'
        vol = {
            "name": v.get('volume_name'),
            "size": v.get('size')
        }
        volume = volume_actives.add(opensdk, **vol)
        request_data.user_id = _user.id
        request_data.volume_uuid = volume.id
        request_data.volume_name = v.get('volume_name')
        request_data.size = v.get('size')
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        db_obj = volume_db.create_one(db=db, obj_in=request_data)
        background_thread = run_in_background(wait_volume_status, args=(opensdk, volume, db, jsonable_encoder(db_obj), 'available', 'add'))
    opensdk.close()
    return respon_200(data='')


@volume_router.post("/volume/attachment", dependencies=[Depends(check_permission(["vms:volume:attach"]))], summary="卷挂载")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume_actives.create_attachment(opensdk, instance_uuid=request_data.instance_uuid, volume_uuid=volume_uuid)
    db_obj = volume_db.update_one(db=db, obj_in={'status': 'reserved'}, db_obj=db_vol)
    run_in_background(wait_volume_status, args=(opensdk, volume_uuid, db, jsonable_encoder(db_obj), 'in-use'))
    opensdk.close()
    return respon_200(data=db_obj)


@volume_router.post("/volume/detach", dependencies=[Depends(check_permission(["vms:volume:detach"]))], summary="卷分离")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume_actives.delete_attachment(
        opensdk,
        volume=request_data.volume_uuid,
        server=db_vol.instance_uuid
    )
    db_obj = volume_db.update_one(db=db, obj_in={'status': 'detaching'}, db_obj=db_vol)
    run_in_background(wait_volume_status, args=(opensdk, request_data.volume_uuid, db, db_obj, 'available'))
    opensdk.close()
    return respon_200(data='db_obj')


@volume_router.post("/volume/resize", dependencies=[Depends(check_permission(["vms:volume:resize"]))], summary="卷扩容")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    volume_uuid = request_data.volume_uuid
    db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume = volume_actives.resize(opensdk, volume_uuid=volume_uuid, size=request_data.new_size)
    volume_db.update_one(db=db, db_obj=db_vol, obj_in={'size': request_data.new_size})
    run_in_background(wait_volume_status, args=(opensdk, volume, db, db_vol, 'available'))
    opensdk.close()
    return respon_200(data='db_obj')


@volume_router.post("/volume/snapshot/add", dependencies=[Depends(check_permission(["vms:volume:addsnapshot"]))], summary="卷快照")
async def volume_attachment(request_data: VolumeActive, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    opensdk = get_openstacksdk(db)
    volume_uuid = request_data.volume_uuid
    volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
    volume_actives.create_snapshot(opensdk, volume_uuid=volume_uuid, snapshot_name=request_data.snapshot_name)
    opensdk.close()
    return respon_200(data='db_obj')


@volume_router.post("/volume/delete", dependencies=[Depends(check_permission(["vms:volume:delete"]))], summary="卷删除")
async def volume_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _vol = volume_db.get(db=db, id=int(i))
        if volume_actives.get_one(opensdk, _vol.volume_uuid) is None:
            volume_db.remove(db=db, id=int(i))
        else:
            if _vol.status == 'in-use':
                return respon_2000(data='', code=4044, msg='卷正在使用中无法删除')
            volume_db.update_one(db=db, db_obj=_vol, obj_in={'status': 'deleting'})
            if _vol.volume_uuid:
                o_vol = volume_actives.get_one(opensdk, _vol.volume_uuid)
                if o_vol:
                    volume_db.remove(db=db, id=int(i))
                    volume_actives.delete(opensdk, _vol.volume_uuid)
                    run_in_background(wait_volume_status, args=(opensdk, _vol.volume_uuid, db, jsonable_encoder(_vol), 'deleted', 'delete'))
                else:
                    volume_db.remove(db=db, id=int(i))
            else:
                volume_db.remove(db=db, id=int(i))
    opensdk.close()
    return respon_200(data='')


@volume_router.post("/volume/info", dependencies=[Depends(check_permission(["vms:volume:info"]))], summary="卷详情")
async def permission_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = volume_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@volume_router.post("/volume/update",dependencies=[Depends(check_permission(["vms:volume:update"]))], summary="卷更新")
async def volume_update(request_data: OpenstackVolumeUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.dataDisk:
        volume_obj = volume_db.get(db=db, id=i['uniqueId'])
        volume_actives.renma(opensdk, volume_uuid=volume_obj.volume_uuid, name=i['volume_name'])
        data = volume_db.update_one(db=db, db_obj=volume_obj, obj_in={'volume_name': i['volume_name']})
    opensdk.close()
    return respon_200(data='')
