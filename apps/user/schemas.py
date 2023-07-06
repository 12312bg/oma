#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   schemas.py
@Time    :   2023/06/09 11:19:10
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''

from typing import Optional
from pydantic import BaseModel, Field, Required


class PageList(BaseModel):
    page: int = 1
    size: int = 10


class UserCreate(BaseModel):
    """user add"""
    user_name: Optional[str] = None
    user_password: Optional[str] = None
    user_email: Optional[str] = None
    remark: Optional[str] = None


class UserDelete(BaseModel):
    id: int


class UserUpdate(BaseModel):
    """user UserUpdate"""
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    remark: Optional[str] = None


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
    role_key: Optional[str] = Field(..., description="角色key")
    status: Optional[int] = Field(..., description="角色状态")
    sort: Optional[int] = Field(..., description="显示顺序")
    create_time: Optional[int] = Field(..., description="创建时间")
    remark: Optional[str] = Field(..., description="备注")
    role_menus: Optional[list] = []


class RoleUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(..., description="角色名")
    role_key: Optional[str] = Field(..., description="角色key")
    status: Optional[int] = Field(..., description="角色状态")
    sort: Optional[int] = Field(..., description="显示顺序")
    create_time: Optional[int] = Field(..., description="创建时间")
    remark: Optional[str] = Field(..., description="备注")


class RoleDel(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class RoleInfo(BaseModel):
    id: Optional[int] = Field(..., description="ID")


# role
class MenuCreate(BaseModel):
    name: Optional[str] = Field(..., description="菜单名")
    icon: Optional[str] = Field(..., description="图标")
    view_path: Optional[str] = Field(..., description="视图地址")
    is_frame: Optional[int] = Field(..., description="是否外部菜单，外部链接")
    is_cache: Optional[int] = Field(..., description="是否缓存")
    visible: Optional[int] = Field(..., description="是否显示")
    spread: Optional[int] = Field(..., description="展开")
    hidden: Optional[int] = Field(..., description="是否隐藏")
    status: Optional[int] = Field(..., description="状态")
    sort: Optional[int] = Field(..., description="排序")
    type: Optional[int] = Field(..., description="类型")
    component: Optional[str] = Field(..., description="组件路径")
    pid: Optional[int] = Field(..., description="父菜单")
    create_time: Optional[int] = Field(..., description="创建时间")
    remark: Optional[str] = Field(..., description="备注")


class MenuUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(..., description="菜单名")
    icon: Optional[str] = Field(..., description="图标")
    view_path: Optional[str] = Field(..., description="视图地址")
    is_frame: Optional[int] = Field(..., description="是否外部菜单，外部链接")
    is_cache: Optional[int] = Field(..., description="是否缓存")
    visible: Optional[int] = Field(..., description="是否显示")
    spread: Optional[int] = Field(..., description="展开")
    hidden: Optional[int] = Field(..., description="是否隐藏")
    status: Optional[int] = Field(..., description="状态")
    sort: Optional[int] = Field(..., description="排序")
    type: Optional[int] = Field(..., description="类型")
    component: Optional[str] = Field(..., description="组件路径")
    pid: Optional[int] = Field(..., description="父菜单")
    create_time: Optional[int] = Field(..., description="创建时间")
    remark: Optional[str] = Field(..., description="备注")


class MenuDel(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class MenuInfo(BaseModel):
    id: Optional[int] = Field(..., description="ID")


class PermissionCreate(BaseModel):
    name: Optional[str] = Field(None, description="名称")
    method: Optional[str] = Field(None, description="方法")
    api_url: Optional[str] = Field(None, description="api_url")
    web_url: Optional[str] = Field(None, description="weburl")
    identification: Optional[str] = Field(..., description="权限标识")
    visible: Optional[int] = Field(None, description="是否可见")
    menu_id: Optional[int] = Field(None, description="菜单")
    sort: Optional[int] = Field(None, description="排序")
    status: Optional[int] = Field(None, description="状态")
    create_time: Optional[int] = Field(None, description="创建时间")
    remark: Optional[str] = Field(None, description="备注")
