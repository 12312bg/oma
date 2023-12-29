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
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import net_db, subnet_db, network_port_db
from ..schemas import PageList, DataInfo, DataDelete, \
    OpenstackNetUpdate, OpenstackNetCreate, OpenstackSubNetCreate, OpenstackSubNetUpdate, OpenstackNetPortUpdate, OpenstackNetPortCreate, \
    OpnestackNetportAttach
from ..openstakapis import get_openstacksdk
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.user.crud import users_db
from apps.openstack.active.network import sub_network_active, network_active, netport_active
from apps.openstack.active.active_wait import wait_network_port_status

net_router = APIRouter(tags=['net'])


@net_router.post("/net/list", dependencies=[Depends(check_permission(["vms:net:list"]))], summary="网络列表")
async def net_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    if not _user.is_superman and _user.user_name != "cloud":
        filters['user_id'] = _user.id
    data = net_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/net/option/list", dependencies=[Depends(check_permission(["vms:net:list"]))], summary="网络列表")
async def net_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    filters_exp = []
    if not _user.is_superman and _user.user_name != "cloud":
        filters_exp.append({'name': ['user_id', 'is_shared'], 'exp': 'or_equal', 'value': [int(_user.id), 1]})
    data = net_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters)
    for i in data['dataList']:
        _user = users_db.get_one(db=db, id=i.user_id)
        i.username = ''
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@net_router.post("/net/add", dependencies=[Depends(check_permission(["vms:net:add"]))], summary="网络添加")
async def net_add(request_data: OpenstackNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    # print(jsonable_encoder(request_data))
    opensdk = get_openstacksdk(db)
    net_data = {
        'name': request_data.name,
        'admin_state_up': True,
        'provider_network_type': request_data.provider_network_type,
        'provider_physical_network': request_data.provider_physical_network,
        'provider_segmentation_id': request_data.provider_segmentation_id,
        'shared': request_data.is_shared}
    if request_data.provider_network_type == 'flat':
        del net_data['provider_segmentation_id']
    network = network_active.openstack_add_net(opensdk=opensdk, **net_data)
    request_data.net_uuid = network.id
    request_data.user_id = _user.id
    _net = net_db.create_one(db=db, obj_in=request_data)

    if request_data.is_subnet and request_data.subnet_name and request_data.subnet_ipversion and request_data.subnet_mask:
        dhcp_pool = []
        if not request_data.subnet_gateway:
            request_data.subnet_gateway = None
        if request_data.subnet_pools:
            dhcp_sql = request_data.subnet_pools.replace('\n', '\\n')
            for i in request_data.subnet_pools.split('\n'):
                dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
        else:
            dhcp_sql = None
        if request_data.subnet_dns:
            subnet_dns = request_data.subnet_dns.split('\n')
            dns_sql = request_data.subnet_dns.replace('\n', '\\n')
        else:
            subnet_dns = None
            dns_sql = None
        if request_data.subnet_is_pools:
            subbet_data = {
                'network_id': network.id,
                'name': request_data.subnet_name,
                'cidr': request_data.subnet_mask,
                'ip_version': request_data.subnet_ipversion[-1],
                'gateway_ip': request_data.subnet_gateway,
                'enable_dhcp': request_data.subnet_is_pools,
                'dns_nameservers': subnet_dns,
                'allocation_pools': dhcp_pool
            }
        else:
            subbet_data = {
                'network_id': network.id,
                'name': request_data.subnet_name,
                'cidr': request_data.subnet_mask,
                'ip_version': request_data.subnet_ipversion[-1],
                'gateway_ip': request_data.subnet_gateway,
                'enable_dhcp': request_data.subnet_is_pools
            }
        subnet = sub_network_active.add_subnet(opensdk, **subbet_data)
        run_in_background(wait_network_port_status, args=(opensdk, subnet, db, subnet, _user.id, "ACTIVE", 'add_subnet'))
        subnet_data = {
            'name': request_data.subnet_name, 'dns_nameservers': dns_sql, 'network_id': network.id,
            'gateway_ip': request_data.subnet_gateway, 'ip_version': request_data.subnet_ipversion,
            'allocation_pools': dhcp_sql, 'cidr': request_data.subnet_mask,
            'is_dhcp_enabled': request_data.subnet_is_pools, 'is_gateway_enabled': request_data.subnet_is_gateway,
            'net_id': _net.id, 'user_id': request_data.user_id, 'subnet_uuid': subnet.id, 'create_time': request_data.create_time,
            'status': request_data.status}
        _subnet = subnet_db.create_one(db=db, obj_in=subnet_data)
    opensdk.close()
    return respon_200(data=_net)


@net_router.post("/net/delete", dependencies=[Depends(check_permission(["vms:net:delete"]))], summary="网络删除")
async def net_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    if request_data.ids:
        for i in request_data.ids:
            _net = net_db.get(db=db, id=int(i))
            network_active.openstack_delete_net(opensdk, _net.net_uuid)
            data = net_db.remove(db=db, id=int(i))
    opensdk.close()
    return respon_200(data="")


@net_router.post("/net/info", dependencies=[Depends(check_permission(["vms:net:info"]))], summary="网络详情")
async def net_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = net_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@net_router.post("/net/update", dependencies=[Depends(check_permission(["vms:net:update"]))], summary="网络更新")
async def net_update(request_data: OpenstackNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _net = net_db.get(db=db, id=request_data.id)
    # print(jsonable_encoder(request_data))
    network = opensdk.conn.network.get_network(_net.net_uuid)
    network.name = request_data.name
    network.shared = request_data.is_shared
    network.provider_network_type = request_data.provider_network_type
    network.provider_physical_network = request_data.provider_physical_network
    network.provider_segmentation_id = request_data.provider_segmentation_id
    opensdk.conn.network.update_network(network)
    data = net_db.update_one(db=db, db_obj=_net, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data)


@net_router.post("/subnet/list", dependencies=[Depends(check_permission(["vms:subnet:list"]))], summary="子网网络列表")
async def subnet_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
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
async def subnet_add(request_data: OpenstackSubNetCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    opensdk = get_openstacksdk(db)
    dhcp_pool = []
    dhcp_pool_sql = ''
    _net = net_db.get_filter(db=db, filters={'net_uuid': request_data.network_id})
    if not request_data.gateway_ip:
        request_data.gateway_ip = None

    subbet_data = {
        'network_id': request_data.network_id,
        'name': request_data.name,
        'cidr': request_data.cidr,
        'ip_version': request_data.ip_version[-1],
        'gateway_ip': request_data.gateway_ip,
        'is_dhcp_enabled': request_data.is_dhcp_enabled
    }
    if request_data.dns_nameservers:
        subnet_dns = request_data.dns_nameservers.split('\n')
        dns_sql = request_data.dns_nameservers
        subbet_data['dns_nameservers'] = subnet_dns
    else:
        dns_sql = None
        subbet_data['dns_nameservers'] = None
    if request_data.allocation_pools:
        dhcp_pool_sql = request_data.allocation_pools
        for i in request_data.allocation_pools.split('\n'):
            dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
        subbet_data['allocation_pools'] = dhcp_pool

    subnet = sub_network_active.add_subnet(opensdk, **subbet_data)
    run_in_background(wait_network_port_status, args=(opensdk, subnet, db, subnet, _user.id, "ACTIVE", 'add_subnet'))
    subnetdata = {
        'name': request_data.name, 'dns_nameservers': dns_sql, 'network_id': request_data.network_id,
        'gateway_ip': request_data.gateway_ip, 'ip_version': request_data.ip_version[-1],
        'allocation_pools': dhcp_pool_sql, 'cidr': request_data.cidr,
        'is_dhcp_enabled': request_data.is_dhcp_enabled, 'is_gateway_enabled': request_data.is_gateway_enabled,
        'net_id': _net.id, 'user_id': request_data.user_id, 'subnet_uuid': subnet.id, 'create_time': request_data.create_time,
        'status': request_data.status}
    _subnet = subnet_db.create_one(db=db, obj_in=subnetdata)
    opensdk.close()
    return respon_200(data=_subnet)


@net_router.post("/subnet/delete", dependencies=[Depends(check_permission(["vms:subnet:delete"]))], summary="子网络删除")
async def subnet_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    code = 2000
    msg = ''
    if request_data.ids:
        for i in request_data.ids:
            _net = subnet_db.get(db=db, id=int(i))
            prot_data = network_port_db.get_list(db=db, page=0, filters={'subnet_uuid': _net.subnet_uuid})
            for p in prot_data['dataList']:
                if p.device_owner == "network:dhcp":
                    continue
                if p.status == "ACTIVE":
                    code = 4109
                    msg = f'端口{p.ip}正在使用中,无法删除'
                else:
                    netport_active.openstack_delete_netport(opensdk, p.port_uuid)
                    network_port_db.remove(db=db, id=p.id)
            if code == 2000:
                data = subnet_db.remove(db=db, id=int(i))
                sub_network_active.openstack_delete_subnet(opensdk, _net.subnet_uuid)
    opensdk.close()
    return respon_200(data="", code=code, msg=msg)


@net_router.post("/subnet/update", dependencies=[Depends(check_permission(["vms:subnet:update"]))], summary="子网络更新")
async def net_update(request_data: OpenstackSubNetUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    dhcp_pool = []
    if not request_data.is_gateway_enabled:
        request_data.gateway_ip = None

    if request_data.allocation_pools:
        if ',' in request_data.allocation_pools:
            for i in request_data.allocation_pools.split('\n'):
                dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
        else:
            raise HTTPException(status_code=4045, detail='DHCP地址格式错误')

    if request_data.dns_nameservers:
        subnet_dns = request_data.dns_nameservers.split('\n')
    else:
        subnet_dns = None

    _net = subnet_db.get(db=db, id=request_data.id)
    network = opensdk.conn.network.get_subnet(_net.subnet_uuid)
    network.gateway_ip = request_data.gateway_ip
    network.name = request_data.name
    network.is_dhcp_enabled = request_data.is_dhcp_enabled
    network.allocation_pools = dhcp_pool
    network.dns_nameservers = subnet_dns
    sub_network_active.openstack_update_subnet(opensdk, network)
    data = net_db.update_one(db=db, db_obj=_net, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data)


@net_router.post("/netport/list", dependencies=[Depends(check_permission(["vms:netport:list"]))], summary="网络端口列表")
async def netport_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    filters = {}
    if request_data.net_uuid:
        filters['network_id'] = request_data.net_uuid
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
async def netport_add(request_data: OpenstackNetPortCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    subnet_uuid = request_data.subnet_uuid
    _data = {
        "name": request_data.name,
        "network_id": request_data.network_id,
    }
    if request_data.mac_address:
        _data['mac_address'] = request_data.mac_address
    if request_data.port_type == 'ip':
        _data['fixed_ips'] = [{'ip_address': request_data.ip}]
    elif request_data.port_type == 'subnet':
        _data['fixed_ips'] = [{'subnet_id': subnet_uuid}]
    _port = netport_active.openstack_add_netport(opensdk=opensdk, **_data)
    request_data.fixed_ips = json.dumps(_port.fixed_ips)
    request_data.ip = _port.fixed_ips[0]['ip_address']
    request_data.mac_address = _port.mac_address
    request_data.subnet_uuid = _port.fixed_ips[0]['subnet_id']
    request_data.status = _port.status
    request_data.port_uuid = _port.id
    data = network_port_db.create_one(db=db, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data)


@net_router.post("/netport/delete", dependencies=[Depends(check_permission(["vms:netport:delete"]))], summary="网络端口删除")
async def netport_add(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    if request_data.ids:
        for i in request_data.ids:
            _net = network_port_db.get(db=db, id=int(i))
            netport_active.openstack_delete_netport(opensdk, _net.port_uuid, is_except=False)
            data = network_port_db.remove(db=db, id=int(i))
    opensdk.close()
    return respon_200(data="")


@net_router.post("/netport/update", dependencies=[Depends(check_permission(["vms:netport:update"]))], summary="网络端口更新")
async def netport_update(request_data: OpenstackNetPortUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _port = network_port_db.get(db=db, id=request_data.id)
    network_port = opensdk.conn.network.get_port(_port.port_uuid)
    network_port.name = request_data.name
    netport_active.openstack_update_netport(opensdk, network_port)
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in={'name': request_data.name})
    opensdk.close()
    return respon_200(data=data)


@net_router.post("/netport/allowip", dependencies=[Depends(check_permission(["vms:netport:update"]))], summary="网络端口白名单")
async def netport_update(request_data: OpenstackNetPortUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    # print(jsonable_encoder(request_data))
    opensdk = get_openstacksdk(db)
    port = netport_active.openstack_netport_get(opensdk, request_data.port_uuid)
    # print(port.allowed_address_pairs)
    allowed_ips = port.allowed_address_pairs or []
    print(allowed_ips)
    allowed_ips.append({'ip_address': request_data.ip,'mac_address':request_data.mac_address})
    print(allowed_ips)
    port.allowed_address_pairs = []
    netport_active.openstack_update_netport(opensdk, port)
    port.allowed_address_pairs = allowed_ips
    netport_active.openstack_update_netport(opensdk, port)
    opensdk.close()
    return respon_200(data="data")


@net_router.post("/netport/attach", dependencies=[Depends(check_permission(["vms:netport:attach"]))], summary="网络端口挂载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _port = network_port_db.get(db=db, id=request_data.id)
    ret = opensdk.interfaceattach(server_id=request_data.instance_uuid, port_id=request_data.port_uuid)
    if ret.status_code != 200:
        raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail="关联失败")
    update_data = {'device_id': request_data.instance_uuid, 'instance_uuid': request_data.instance_uuid,
                   'status': 'ACTIVE'}
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in=update_data)

    opensdk.close()
    return respon_200(data=data)


@net_router.post("/netport/detach", dependencies=[Depends(check_permission(["vms:netport:detach"]))], summary="网络端口卸载")
async def interface_attach(request_data: OpnestackNetportAttach, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    _port = network_port_db.get(db=db, id=request_data.id)
    ret = opensdk.interfacedetach(request_data.instance_uuid, _port.port_uuid)
    update_data = {'device_id': '', 'status': 'DOWN', 'device_owner': '', 'binding_host_id': '', "instance_uuid": ''}
    if _port.name:
        pass
    data = network_port_db.update_one(db=db, db_obj=_port, obj_in=update_data)
    opensdk.close()
    return respon_200(data=data)
