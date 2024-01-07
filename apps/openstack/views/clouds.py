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
from ..crud import cluster_db, resource_db, instance_db, flavor_db, image_db, volume_db, image_db, net_db, host_db, network_port_db, network_nat_db, subnet_db, safe_group_rule_db, safe_group_db
from ..schemas import PageList, DataInfo, DataDelete, ClusterUpdate, ClusterCreate, OpenstackResourcesUpdate, OpenstackResourcesCreate
from ..openstakapis import get_openstacksdk
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.openstack.rsync.all_sync import allsync, allupdate
from apps.user.crud import users_db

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
    for id in request_data.ids:
        instance_db.removeall(db=db)
        flavor_db.removeall(db=db)
        image_db.removeall(db=db)
        volume_db.removeall(db=db)
        host_db.removeall(db=db)
        network_port_db.removeall(db=db)
        subnet_db.removeall(db=db)
        net_db.removeall(db=db)
        safe_group_db.removeall(db=db)
        safe_group_rule_db.removeall(db=db)
        network_nat_db.removeall(db=db)
        # data = cluster_db.remove(db=db, id=int(id))
    return respon_200(data='')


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
    _resource = resource_db.get_filter(db=db, filters={'user_id': _user.id})
    if not _resource:
        _resource = resource_db.create_one(db=db, obj_in={'mem': 0, 'cpu': 0, 'volume': 0, 'user_id': _user.id})
    _instance = instance_db.get_list(db=db, page=0, filters={'user_id': _user.id})
    total_ram = jsonable_encoder(_resource.mem)
    total_cpu = jsonable_encoder(_resource.cpu)
    total_disk = jsonable_encoder(_resource.volume)
    used_ram = 0
    used_cpu = 0
    used_disk = 0
    for i in _instance['dataList']:
        if i.ram is None:
            i.ram = 0
        if i.vcpus is None:
            i.vcpus = 0
        if i.disk is None:
            i.disk = 0
        used_ram = used_ram + i.ram
        used_cpu = used_cpu + i.vcpus
        used_disk = used_disk + i.disk
    if total_ram != 0:
        ramusedrate = used_ram / total_ram * 100
    else:
        ramusedrate = total_ram
    if total_cpu != 0:
        cpuusedrate = used_cpu / total_cpu * 100
    else:
        cpuusedrate = total_cpu
    if total_disk != 0:
        if total_disk is None:
            diskusedrate = 0
        else:
            diskusedrate = used_disk / total_disk * 100
    else:
        diskusedrate = total_disk

    cpu_data = {'type': 'cpu', 'type-text': 'cpu', 'data': {'total': total_cpu, 'used': used_cpu, "usedRate": cpuusedrate}, 'unit': '核'}
    ram_data = {'type': 'ram', 'type-text': '内存', 'data': {'total': total_ram, 'used': used_ram, 'usedRate': ramusedrate}, 'unit': 'G'}
    disk_data = {'type': 'disk', 'type-text': '存储', 'data': {'total': total_disk, 'used': used_disk, 'usedRate': diskusedrate},
                 'unit': 'G'}

    used_data = [cpu_data, ram_data, disk_data]
    instance_number = instance_db.get_count(db=db, filters={'user_id': _user.id})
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
    data_new = {'data_info': data_info, 'resource': jsonable_encoder(_resource), 'used_data': used_data}
    return respon_2000(data=data_new)


@resource_router.post("/dashboard/info", summary="基础信息")
async def dashboard_info(db=Depends(get_db), _user=Depends(get_active_user)):
    instance_number = instance_db.get_count(db=db, filters={'user_id': _user.id})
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
    return respon_2000(data=data_info)


@resource_router.post("/dashboard/instance", summary="instance")
async def dashboard_instance(db=Depends(get_db), _user=Depends(get_active_user)):
    _instance_run = instance_db.get_count(db=db, filters={'user_id': _user.id, 'status': 'ACTIVE'})
    _instance_shutdown = instance_db.get_count(db=db, filters={'user_id': _user.id, 'status': 'SHUTOFF'})
    _instance = instance_db.get_count(db=db, filters={'user_id': _user.id})
    data = {'columns': ['name', 'value'], 'rows': [{'name': '运行', "value": _instance_run},
                                                   {'name': '关机', 'value': _instance_shutdown},
                                                   {'name': '其他', 'value': _instance - _instance_shutdown - _instance_run}]}
    return respon_2000(data=data)


@resource_router.post("/rsync/update", summary="资源详情")
async def resource_info(db=Depends(get_db)):
    cloud_obj = cluster_db.get_filter(db=db, filters={})
    if cloud_obj:
        opensdk = get_openstacksdk(db=db, cloud=cloud_obj)
        allupdate(db=db, opensdk=opensdk)
        opensdk.close()
    else:
        pass
    return respon_200(data='')


@resource_router.post("/rsync/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:rsync:all"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db=db)
    allsync(db=db, opensdk=opensdk)
    opensdk.close()
    return respon_200(data='')


@resource_router.post("/resource/total", summary="资源详情")
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    total_ram = 0
    total_cpu = 0
    total_disk = 0
    new_ram = 0
    new_cpu = 0
    new_disk = 0
    try:
        _host = host_db.get_list(db=db, page=0)
        for i in _host['dataList']:
            if i.ram_allocation_ratio:
                ram_allocation_ratio = i.ram_allocation_ratio
            else:
                ram_allocation_ratio = 1
            if i.cpu_allocation_ratio:
                cpu_allocation_ratio = i.cpu_allocation_ratio
            else:
                cpu_allocation_ratio = 1
            total_ram = total_ram + i.memory_size * ram_allocation_ratio
            total_cpu = total_cpu + i.vcpus * cpu_allocation_ratio
            total_disk = total_disk + i.local_disk_size
        _users = users_db.get_data(db=db)
        for i in _users:
            if i.id == request_data.user_id:
                print(i.user_id)
            else:
                _res = resource_db.get_filter(db=db, filters={'user_id': i.id})
                new_ram = new_ram + _res.mem
                new_cpu = new_cpu + _res.cpu
                new_disk += _res.volume

    except Exception as e:
        print(e)
    total_data = {'total_ram': int(total_ram / 1024) - new_ram, 'total_cpu': total_cpu - new_cpu, "total_disk": total_disk - new_disk}
    if int(total_ram / 1024) - new_ram < 0:
        total_data['total_ram'] = 0
    if total_cpu - new_cpu < 0:
        total_data['total_cpu'] = 0
    if total_disk - new_disk < 0:
        total_data['total_disk'] = 0
    return respon_2000(data=total_data)
