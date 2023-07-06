#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routes.py
@Time    :   2023/06/09 15:20:00
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
from rich import print
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from .crud import users_db, menu_db, permission_db, role_db
from .schemas import PageList, UserList, UserCreate, UserDelete, UserInfo, UserUpdate, RoleCreate, RoleUpdate, RoleDel, RoleInfo, MenuDel, MenuCreate, MenuUpdate, MenuInfo, \
    PermissionCreate
from utils.exception import ExceptionStatus
from apps.common.depends import get_active_user
from fastapi.encoders import jsonable_encoder

user_router = APIRouter(tags=['users'])
role_router = APIRouter(tags=['roles'])
menu_router = APIRouter(tags=['menus'])
permission_router = APIRouter(tags=['permissions'])


@user_router.post("/user/list", summary="用户列表")
async def user_list(request_data: UserList, db=Depends(get_db)):
    data = users_db.get_list(db=db)
    return respon_200(data=data)


@user_router.post("/user/add", summary="用户添加")
async def user_add(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


@user_router.post("/user/delete", summary="用户删除")
async def user_delete(request_data: UserDelete, db=Depends(get_db)):
    data = users_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@user_router.post("/user/info", summary="用户详情")
async def user_inf(request_data: UserInfo, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


@user_router.post("/user/update", summary="用户更新")
async def user_update(request_data: UserUpdate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


# role
@role_router.post("/role/list", summary="角色列表")
async def role_list(request_data: PageList, db=Depends(get_db)):
    data = role_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@role_router.post("/role/add", summary="角色添加")
async def role_add(request_data: RoleCreate, db=Depends(get_db)):
    data = role_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@role_router.post("/role/delete", summary="角色删除")
async def role_delete(request_data: RoleDel, db=Depends(get_db)):
    data = role_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@role_router.post("/role/info", summary="角色详情")
async def role_inf(request_data: RoleInfo, db=Depends(get_db)):
    data = role_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@role_router.post("/role/update", summary="角色更新")
async def user_update(request_data: RoleUpdate, db=Depends(get_db)):
    data = users_db.update(db=db, user_data=request_data)
    return respon_200(data=data)


# menu
@menu_router.post("/menu/list", summary="菜单列表")
async def role_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    print(jsonable_encoder(_user))
    data = menu_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@menu_router.post("/menu/auth/list", summary="菜单列表")
async def role_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    menu_list = []
    permission_list = []
    for i in _user.user_roles:
        print(jsonable_encoder(i))
    data = menu_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@menu_router.post("/menu/add", summary="菜单权限添加")
async def role_add(request_data: MenuCreate, db=Depends(get_db)):
    data = menu_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@menu_router.post("/menu/delete", summary="菜单删除")
async def role_delete(request_data: MenuDel, db=Depends(get_db)):
    data = menu_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@menu_router.post("/menu/info", summary="菜单详情")
async def role_inf(request_data: MenuInfo, db=Depends(get_db)):
    data = menu_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@menu_router.post("/menu/update", summary="菜单更新")
async def user_update(request_data: MenuUpdate, db=Depends(get_db)):
    data = menu_db.update(db=db, user_data=request_data)
    return respon_200(data=data)


# permission
@permission_router.post("/permission/list", summary="权限列表")
async def permission_list(request_data: PageList, db=Depends(get_db)):
    data = permission_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=data)


@permission_router.post("/permission/add", summary="权限添加")
async def permission_add(request_data: PermissionCreate, db=Depends(get_db)):
    data = permission_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@permission_router.post("/permission/delete", summary="权限删除")
async def permission_delete(request_data: MenuDel, db=Depends(get_db)):
    data = permission_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@permission_router.post("/permission/info", summary="权限详情")
async def permission_inf(request_data: MenuInfo, db=Depends(get_db)):
    data = permission_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@permission_router.post("/permission/update", summary="权限更新")
async def permission_update(request_data: MenuUpdate, db=Depends(get_db)):
    data = permission_db.update(db=db, user_data=request_data)
    return respon_200(data=data)
