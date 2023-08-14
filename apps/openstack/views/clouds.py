# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  clouds.py
@time   :  2023/8/14  16:40
@version:  1.0
@Desc   :  None
"""
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import cluster_db, resource_db, instance_db, volume_db, image_db, net_db, host_db
from ..schemas import PageList, DataInfo, DataDelete, ClusterUpdate, ClusterCreate, OpenstackResourcesUpdate, OpenstackResourcesCreate
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.openstack.rsync.all_sync import allsync

resource_router = APIRouter(tags=['resource'])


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


@resource_router.post("/rsync/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:resource:info"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    allsync()
    return respon_200(data='')
