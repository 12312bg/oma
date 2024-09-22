#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   schemas.py
@Time    :   2023/06/09 11:19:10
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
import time
from typing import Optional, Any
from pydantic import BaseModel, Field, Required


class PageList(BaseModel):
    page: Optional[int] = 1
    size: Optional[int] = 10


class DataId(BaseModel):
    id: Optional[int]


class UserRest(BaseModel):
    id: int
    user_password: Optional[str]
    old_password: Optional[str]
    new_password: Optional[str]
    confirm_password: Optional[str]


class UserOut(BaseModel):
    user_name: Optional[str] = None
    nickname: Optional[str] = None
    user_email: Optional[str] = None
    user_type: Optional[int] = None
    user_status: Optional[int] = None
    user_avatar: Optional[str] = None
    is_active: Optional[int] = None
    is_superman: Optional[int] = None
    create_time: Optional[int] = None
    update_time: Optional[int] = None
    remark: Optional[str] = None
    user_roles: Optional[list] = []

    class Config:
        orm_mode = True


class UserCreate(BaseModel):
    """user add"""
    user_name: str = Field(..., description="登录名")
    user_password: Optional[str] = Field(..., description="密码")
    nickname: Optional[str] = Field(..., description="昵称")
    user_email: Optional[str] = Field(None, description="邮箱")
    user_phone: Optional[int] = Field(None, description="手机")
    remark: Optional[str] = Field(None, description="角色名")
    user_roles: Optional[list] = []


class UserDelete(BaseModel):
    id: Optional[int] = None
    ids: Optional[list] = []


class UserUpdate(BaseModel):
    """user UserUpdate"""
    id: int
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    nickname: str
    user_phone: Optional[int] = Field(None, description="手机")
    remark: Optional[str] = None
    user_roles: Optional[list] = []


class UserInfo(BaseModel):
    id: int


class UserRegister(BaseModel):
    """user UserRegister"""
    user_name: str
    user_email: str
    user_password: str


class UserList(BaseModel):
    page: int = 1
    size: int = 10


class UserGetToken(BaseModel):
    user_name: str
    user_password: str
    user_email: Optional[str]


# role
class RoleCreate(BaseModel):
    name: Optional[str] = Field(..., description="角色名")
    role_key: Optional[str] = Field(None, description="角色key")
    status: Optional[int] = Field(None, description="角色状态")
    sort: Optional[int] = Field(0, description="显示顺序")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    remark: Optional[str] = Field(None, description="备注")
    role_menus: Optional[list] = []
    role_menus_ids: Optional[list] = []


class RoleUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(..., description="角色名")
    role_key: Optional[str] = Field(..., description="角色key")
    status: Optional[int] = Field(..., description="角色状态")
    sort: Optional[int] = Field(..., description="显示顺序")
    create_time: Optional[int] = Field(..., description="创建时间")
    remark: Optional[str] = Field(..., description="备注")
    # role_menus: Optional[list] = []
    role_menus_ids: Optional[list] = []


class RoleDel(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class RoleInfo(BaseModel):
    id: Optional[int] = Field(..., description="ID")


# role
class MenuCreate(BaseModel):
    name: Optional[str] = Field(None, description="菜单名")
    icon: Optional[str] = Field(None, description="图标")
    title: Optional[str] = Field(None, description="路由名称")
    redirect: Optional[str] = Field(None, description="路由名称")
    web_url: Optional[str] = Field(None, description="视图地址")
    is_frame: Optional[int] = Field(0, description="是否外部菜单，外部链接")
    is_cache: Optional[int] = Field(0, description="是否缓存")
    visible: Optional[int] = Field(1, description="是否显示")
    spread: Optional[int] = Field(0, description="展开")
    hidden: Optional[int] = Field(0, description="是否隐藏")
    status: Optional[int] = Field(0, description="状态")
    sort: Optional[int] = Field(0, description="排序")
    type: Optional[int] = Field(0, description="类型")
    component: Optional[str] = Field(None, description="组件路径")
    pid: Optional[int] = Field(0, description="父菜单")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    remark: Optional[str] = Field(None, description="备注")
    menu_permissions: Optional[list] = Field([], description="菜单权限")
    menu_permissions_ids: Optional[list] = Field([], description="菜单权限")


class MenuUpdate(BaseModel):
    id: Optional[int] = Field(None, description="ID")
    name: Optional[str] = Field(None, description="路由名称")
    icon: Optional[str] = Field(None, description="图标")
    title: Optional[str] = Field(None, description="菜单名")
    redirect: Optional[str] = Field(None, description="路由名称")
    is_frame: Optional[int] = Field(None, description="是否外部菜单，外部链接")
    is_cache: Optional[int] = Field(None, description="是否缓存")
    visible: Optional[int] = Field(None, description="是否显示")
    spread: Optional[int] = Field(None, description="展开")
    hidden: Optional[int] = Field(None, description="是否隐藏")
    status: Optional[int] = Field(None, description="状态")
    sort: Optional[int] = Field(None, description="排序")
    web_url: Optional[str] = Field(None, description="组件路径")
    type: Optional[int] = Field(None, description="类型")
    component: Optional[str] = Field(None, description="组件路径")
    pid: Optional[int] = Field(None, description="父菜单")
    create_time: Optional[int] = Field(None, description="创建时间")
    remark: Optional[str] = Field(None, description="备注")
    menu_permissions: Optional[list] = Field([], description="菜单权限")
    menu_permissions_ids: Optional[list] = Field([], description="菜单权限")


class MenuDel(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class MenuInfo(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class PermissionCreate(BaseModel):
    name: Optional[str] = Field(None, description="名称")
    method: Optional[str] = Field('POST', description="方法")
    api_url: Optional[str] = Field(None, description="api_url")
    identification: Optional[str] = Field(..., description="权限标识")
    status: Optional[int] = Field(0, description="状态")
    pid: Optional[int] = Field(0, description="pid")
    type: Optional[int] = Field(0, description="类型")
    sort: Optional[int] = Field(0, description="排序")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    remark: Optional[str] = Field(None, description="备注")


class PermissionUpdate(BaseModel):
    id: int
    name: Optional[str] = Field(None, description="名称")
    method: Optional[str] = Field('POST', description="方法")
    api_url: Optional[str] = Field(None, description="api_url")
    identification: Optional[str] = Field(..., description="权限标识")
    status: Optional[int] = Field(0, description="状态")
    pid: Optional[int] = Field(0, description="pid")
    type: Optional[int] = Field(0, description="类型")
    sort: Optional[int] = Field(0, description="排序")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    remark: Optional[str] = Field(None, description="备注")


class GroupCreate(BaseModel):
    name: Optional[str] = Field(None, description="名称")


class GroupUpdate(GroupCreate):
    id: Optional[int]
