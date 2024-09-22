# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  safe.py
@time   :  2023/8/14  16:41
@version:  1.0
@Desc   :  None
"""
from rich import print
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, Request, Form
from db.database import get_db
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..cruds.instance import safe_group_db, safe_group_rule_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, CloudNatUpdate, \
    CloudGroupCreate, CloudGroupRuleCreate, CloudGroupRuleUpdate, CloudGroupUpdate
from apps.common.depends import check_permission, get_active_user, insert_log
from apps.user.crud import users_db

safe_router = APIRouter(tags=['safe'])


# safe group
@safe_router.post("/safe/group/list", dependencies=[Depends(check_permission(["vms:group:list"]))], summary="安全组列表")
async def safe_group_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@safe_router.post("/safe/group/add", dependencies=[Depends(check_permission(["vms:group:add"]))], summary="安全组添加")
async def safe_group_add(request_data: CloudGroupCreate, db=Depends(get_db)):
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
async def safe_group_update(request_data: CloudGroupUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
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
async def safe_group_rule_add(request_data: CloudGroupRuleCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_2000(data='', code=4109, msg='创建失败')


@safe_router.post("/safe/rule/delete", dependencies=[Depends(check_permission(["network:rule:delete"]))], summary="安全组规则删除")
async def safe_group_rule_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    return respon_200(data='')


@safe_router.post("/safe/rule/info", dependencies=[Depends(check_permission(["network:rule:info"]))], summary="安全组规则详情")
async def safe_group_rule_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = safe_group_rule_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@safe_router.post("/safe/rule/update", dependencies=[Depends(check_permission(["network:rule:update"]))], summary="安全组规则更新")
async def safe_group_rule_update(request_data: CloudGroupRuleUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    group_obj = safe_group_rule_db.get(db=db, id=request_data.id)
    data = safe_group_rule_db.update_one(db=db, db_obj=group_obj, obj_in=request_data)
    return respon_200(data=data)


@safe_router.post("/cloud/user/static", summary="资源统计")
async def cloud_user_info(request_data: CloudNatUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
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
