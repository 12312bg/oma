# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  safe.py
@time   :  2023/8/14  16:41
@version:  1.0
@Desc   :  None
"""
from rich import print
import uuid
from jose import jwt
from datetime import timedelta
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException, Request
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import safe_group_db, safe_group_rule_db, network_nat_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackNatUpdate, \
    OpenstackNatCreate, OpenstackGroupCreate, OpenstackGroupRuleCreate, OpenstackGroupRuleUpdate, OpenstackGroupUpdate
from ..openstakapis import get_openstacksdk
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.user.crud import users_db
from apps.openstack.active.network import network_active
from libs.file_data import ini_frps
from core.config import settings

safe_router = APIRouter(tags=['safe'])


# safe group
@safe_router.post("/safe/group/list", dependencies=[Depends(check_permission(["vms:group:list"]))], summary="安全组列表")
async def safe_group_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@safe_router.post("/safe/group/add", dependencies=[Depends(check_permission(["vms:group:add"]))], summary="安全组添加")
async def safe_group_add(request_data: OpenstackGroupCreate, db=Depends(get_db)):
    data = safe_group_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/safe/group/delete", dependencies=[Depends(check_permission(["vms:group:delete"]))], summary="安全组删除")
async def safe_group_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/group/info", dependencies=[Depends(check_permission(["vms:group:info"]))], summary="安全组详情")
async def safe_group_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/group/update", dependencies=[Depends(check_permission(["vms:group:update"]))], summary="安全组更新")
async def safe_group_update(request_data: OpenstackGroupUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    group_obj = safe_group_db.get(db=db, id=request_data.id)
    data = safe_group_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


# safe group rule
@safe_router.post("/safe/rule/list", dependencies=[Depends(check_permission(["network:rule:list"]))], summary="安全组规则列表")
async def safe_group_rule_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_rule_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    for i in data['dataList']:
        i.username = ''
        _user = users_db.get_one(db=db, id=i.user_id)
        if _user:
            i.username = _user.user_name
    return respon_200(data=data)


@safe_router.post("/safe/rule/add", dependencies=[Depends(check_permission(["network:rule:add"]))], summary="安全组规则添加")
async def safe_group_rule_add(request_data: OpenstackGroupRuleCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    group = safe_group_db.get_filter(db=db, filters={'name': 'default'})
    if not request_data.port_range_max:
        request_data.port_range_max = request_data.port_range_min
    if request_data.remote_group_id == "default":
        request_data.remote_group_id = group.group_uuid
    else:
        if not request_data.remote_ip_prefix:
            if request_data.ethertype == "ipv4":
                request_data.remote_ip_prefix = '0.0.0.0/0'
            if request_data.ethertype == "ipv6":
                request_data.remote_ip_prefix = '::/0'

    request_data.security_group_id = group.group_uuid
    _rule = network_active.openstack_create_security_group_rule(opensdk, request_data)
    request_data.rule_uuid = _rule.id
    data = safe_group_rule_db.create_one(db=db, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data)


@safe_router.post("/safe/rule/delete", dependencies=[Depends(check_permission(["network:rule:delete"]))], summary="安全组规则删除")
async def safe_group_rule_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _rule = safe_group_rule_db.get(db=db, id=int(i))
        network_active.openstack_delete_security_group_rule(opensdk, _rule.rule_uuid)
        safe_group_rule_db.remove(db=db, id=int(i))
    opensdk.close()
    return respon_200(data='')


@safe_router.post("/safe/rule/info", dependencies=[Depends(check_permission(["network:rule:info"]))], summary="安全组规则详情")
async def safe_group_rule_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_rule_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/rule/update", dependencies=[Depends(check_permission(["network:rule:update"]))], summary="安全组规则更新")
async def safe_group_rule_update(request_data: OpenstackGroupRuleUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    group_obj = safe_group_rule_db.get(db=db, id=request_data.id)
    data = safe_group_rule_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


# safe group nat
@safe_router.post("/safe/nat/list", dependencies=[Depends(check_permission(["network:nat:list"]))], summary="网络转发列表")
async def safe_nat_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = network_nat_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in data['dataList']:
        user_obj = users_db.get_one(db=db, id=i.user_id)
        if user_obj:
            i.username = user_obj.user_name
    return respon_200(data=data)


@safe_router.post("/safe/nat/add", dependencies=[Depends(check_permission(["network:nat:add"]))], summary="网络转发添加")
async def safe_nat_add(request_data: OpenstackNatCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(request_data))
    request_data.user_id = _user.id
    data = network_nat_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/safe/nat/delete", dependencies=[Depends(check_permission(["network:nat:delete"]))], summary="网络转发删除")
async def safe_nat_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        data = network_nat_db.remove(db=db, id=int(i))
    return respon_200(data='')


@safe_router.post("/safe/nat/info", dependencies=[Depends(check_permission(["network:nat:info"]))], summary="网络转发详情")
async def safe_nat_info(request_data: DataInfo, db=Depends(get_db)):
    data = network_nat_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/nat/update", dependencies=[Depends(check_permission(["network:nat:update"]))], summary="网络转发更新")
async def safe_nat_update(request_data: OpenstackNatUpdate, db=Depends(get_db)):
    group_obj = network_nat_db.get(db=db, id=request_data.id)
    data = network_nat_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/cloud/user/static", summary="资源统计")
async def cloud_user_info(request_data: OpenstackNatUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    """
    :param request_data:
    :param db:
    :return:
    虚拟机总数据量
    """
    data = {
        "vms_count": 10,
    }
    return respon_200(data=data)


@safe_router.get("/frps/{item_path:path}", summary="资源统计")
async def cloud_user_info(item_path: str, request: Request, db=Depends(get_db)):
    print(item_path)
    base_url = request.base_url
    full_url = 'http://172.24.1.42:8866/api/v1/frps'
    print(request.query_params)
    config = {
        "issuer": str(full_url),
        "authorization_endpoint": f"{full_url}/auth",
        "token_endpoint": f"{full_url}/token",
        "userinfo_endpoint": f"{full_url}/userinfo",
        "jwks_uri": f"{full_url}/jwks",
        "response_types_supported": ["code", "token"],
        "subject_types_supported": ["public"],
        "id_token_signing_alg_values_supported": ["RS256"]
    }
    print(config)
    return JSONResponse(config)


@safe_router.post("/frps/token", summary="资源统计")
async def cloud_user_info(request: Request, db=Depends(get_db)):
    print(request.json())
    query_params = request.query_params
    query_param1 = request.query_params.get("param1")
    query_param2 = request.query_params.get("param2", default="default_value")

    # 获取路径参数
    path_params = request.path_params
    path_param1 = request.path_params.get("param1")

    # 获取请求头
    headers = request.headers
    header_value = request.headers.get("Header-Name")

    # 获取请求体中的 JSON 数据
    json_data = await  request.form()


    # 获取请求方法
    http_method = request.method

    data = {
        "query_params": query_params,
        "path_params": path_params,
        "headers": headers,
        "json_data": json_data,
        "http_method": http_method
    }
    print(data)
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(1, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "Bearer"}


from apps.common.security import create_access_token


@safe_router.post("/oidc/token")
async def oidc_authorization(request: Request):
    # 获取从 frps 转发的请求中的 OIDC 令牌
    print(request.headers)
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(1, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "Bearer"}
