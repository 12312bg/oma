# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  networks.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import json
import time
import uuid
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..cruds.instance import network_db, subnet_db, network_port_db
from ..cruds.cloud import cloud_db, cloud_type_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, \
    CloudNetUpdate, CloudNetCreate, CloudSubNetCreate, CloudSubNetUpdate, CloudNetPortUpdate, CloudNetPortCreate, \
    OpnestackNetportAttach
from apps.common.depends import check_permission, get_active_user, get_user_filters
from .. import users_db
from ..services.network import cloud_network_service

net_router = APIRouter(tags=['net'])


@net_router.post("/net/list", dependencies=[Depends(check_permission(["vms:net:list"]))], summary="网络列表")
async def net_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    filters = filters
    filters_exp = []
    if request_data.networks_ids:
        filters_exp.append({'name': 'net_uuid', 'exp': 'contain', 'value': json.loads(request_data.networks_ids)})
    data = network_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, filters_exp=filters_exp)
    for i in data['dataList']:
        i.cloud_icon = '-'
        i.cloud_name = '-'
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
        if i.cloud_id:
            cloud_obj = cloud_db.get_one(db=db, id=i.cloud_id)
            cloud_type = cloud_type_db.get_filter(db=db, filters={'type': cloud_obj.type if cloud_obj else ''})
            i.cloud_icon = cloud_type.icon if cloud_type else ''
            i.cloud_name = cloud_obj.cloud_name if cloud_obj else ''
    return respon_200(data=data)


@net_router.post("/net/option/list", dependencies=[Depends(check_permission(["vms:net:list"]))], summary="网络列表")
async def net_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters_exp = []
    if not _user.is_superman and 'superman' not in _user.role_keys:
        filters_exp.append({'name': ['user_id', 'is_shared'], 'exp': 'or_equal', 'value': [int(_user.id), 1]})
    data = network_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in data['dataList']:
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if i.cloud_id:
            cloud_obj = cloud_db.get(db=db, id=i.cloud_id)
            cloud_type = cloud_type_db.get_filter(db=db, filters={'type': cloud_obj.type})
            i.cloud_icon = cloud_type.icon
        else:
            cloud_type = cloud_type_db.get(db=db, id=0)
            i.cloud_icon = cloud_type.icon
        if i.sub_net:
            i.subnet_data = i.sub_net
        else:
            i.subnet_data = []
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/net/add", dependencies=[Depends(check_permission(["vms:net:add"]))], summary="网络添加")
async def net_add(request_data: CloudNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    # cloud_network_service.create()
    request_data.net_uuid = uuid.uuid1()
    _network = network_db.create_one(db=db, obj_in=request_data)
    if request_data.is_subnet:
        subnet_uuid = uuid.uuid1()
        dhcp_pool = []
        if request_data.subnet_is_pools:
            dns_data = [i for i in request_data.subnet_dns.split('\n')]
            for i in request_data.subnet_pools.split('\n'):
                if ',' in i:
                    dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
        else:
            dns_data = []
        subnet_data = {
            'name': request_data.subnet_name, 'dns_nameservers': json.dumps(dns_data), 'network_id': _network.id,
            'gateway_ip': request_data.subnet_gateway, 'ip_version': request_data.subnet_ipversion,
            'allocation_pools': json.dumps(dhcp_pool), 'cidr': request_data.subnet_mask,
            'is_dhcp_enabled': request_data.subnet_is_pools, 'is_gateway_enabled': request_data.subnet_is_gateway,
            'user_id': request_data.user_id, 'subnet_uuid': subnet_uuid, 'create_time': request_data.create_time,
            'status': request_data.status}
        _subnet = subnet_db.create_one(db=db, obj_in=subnet_data)
    return respon_200(data='')


@net_router.post("/net/delete", dependencies=[Depends(check_permission(["vms:net:delete"]))], summary="网络删除")
async def net_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        network_db.remove(db=db, id=int(i))
    return respon_200(data="")


@net_router.post("/net/info", dependencies=[Depends(check_permission(["vms:net:info"]))], summary="网络详情")
async def net_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = network_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@net_router.post("/net/rename", dependencies=[Depends(check_permission(["cloud:net:rename"]))], summary="网络更新名称")
async def net_update(request_data: CloudNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    network_obj = network_db.get(db=db, id=request_data.id)
    network_db.update_one(db=db, db_obj=network_obj, obj_in={'name': request_data.name})
    return respon_200(data="data")


@net_router.post("/net/update", dependencies=[Depends(check_permission(["vms:net:update"]))], summary="网络更新")
async def net_update(request_data: CloudNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="data")


@net_router.post("/subnet/list", dependencies=[Depends(check_permission(["vms:subnet:list"]))], summary="子网网络列表")
async def subnet_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    print('11111111')
    print(jsonable_encoder(request_data))
    if request_data.net_uuid:
        filters['network_id'] = request_data.net_uuid
    data = subnet_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/subnet/add", dependencies=[Depends(check_permission(["vms:subnet:add"]))], summary="子网网络添加")
async def subnet_add(request_data: CloudSubNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="_subnet")


@net_router.post("/subnet/delete", dependencies=[Depends(check_permission(["vms:subnet:delete"]))], summary="子网络删除")
async def subnet_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="")


@net_router.post("/subnet/update", dependencies=[Depends(check_permission(["vms:subnet:update"]))], summary="子网络更新")
async def net_update(request_data: CloudSubNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="")


@net_router.post("/netport/list", dependencies=[Depends(check_permission(["vms:netport:list"]))], summary="网络端口列表")
async def netport_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    if request_data.net_uuid:
        filters['network_id'] = request_data.net_uuid
    if request_data.instance_uuid:
        filters['instance_uuid'] = request_data.instance_uuid
    data = network_port_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        if i.fixed_ips:
            i.fixed_ips = json.loads(i.fixed_ips)
        else:
            i.fixed_ips = []
        if not i.device_owner:
            i.device_owner = "分离"
    return respon_200(data=data)


@net_router.post("/netport/add", dependencies=[Depends(check_permission(["vms:netport:add"]))], summary="网络端口列表")
async def netport_add(request_data: CloudNetPortCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="")


@net_router.post("/netport/delete", dependencies=[Depends(check_permission(["vms:netport:delete"]))], summary="网络端口删除")
async def netport_add(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="")


@net_router.post("/netport/update", dependencies=[Depends(check_permission(["vms:netport:update"]))], summary="网络端口更新")
async def netport_update(request_data: CloudNetPortUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    netport_obj = network_port_db.get(db=db, id=request_data.id)
    network_port_db.update_one(db=db, db_obj=netport_obj, obj_in={'name': request_data.name})
    return respon_200(data="data")


@net_router.post("/netport/allowip", dependencies=[Depends(check_permission(["vms:netport:update"]))], summary="网络端口白名单")
async def netport_update(request_data: CloudNetPortUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="data")


@net_router.post("/netport/attach", dependencies=[Depends(check_permission(["vms:netport:attach"]))], summary="网络端口挂载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="data")


@net_router.post("/netport/detach", dependencies=[Depends(check_permission(["vms:netport:detach"]))], summary="网络端口卸载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data="data")
