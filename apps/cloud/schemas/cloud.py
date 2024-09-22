# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  schemas.py
@time   :  2023/6/29  21:38
@version:  1.0
@Desc   :  None
"""
import time
from typing import Optional, List
from pydantic import BaseModel, Field, Required


class PageList(BaseModel):
    page: int = 1
    size: int = 10
    type: Optional[str] = None
    instance: Optional[str] = None


class DataDelete(BaseModel):
    id: Optional[int] = None
    ids: Optional[list] = []


class DataInfo(BaseModel):
    id: Optional[str] = None
    user_id: Optional[int] = 1


class CloudCreate(BaseModel):
    cloud_name: Optional[str] = None
    cloud_user: Optional[str] = None
    cloud_pwd: Optional[str] = None
    type_id: Optional[int] = None
    cloud_project: Optional[str] = None
    sys_project: Optional[int] = 0
    status: Optional[str] = "active"
    is_disabled: Optional[int] = None
    is_active: Optional[int] = None
    url: Optional[str] = None
    type: Optional[str] = None
    create_time: Optional[int] = None
    update_time: Optional[int] = None
    rsync_titme: Optional[int] = None


class CloudUpdate(CloudCreate):
    id: int


class CloudTypeCreate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = None
    is_disabled: Optional[int] = None

    icon: Optional[str] = None
    create_time: Optional[int] = int(time.time())


class CloudTypeUpdate(CloudTypeCreate):
    id: int


class CResource(BaseModel):
    user_id: Optional[int] = Field(None, description="用户ID")
    cpu: Optional[int] = Field(0, description="cpu")
    mem: Optional[int] = Field(0, description="mem")
    volume: Optional[int] = Field(0, description="卷")
    net_number: Optional[int] = Field(0, description="网络")
    volume_number: Optional[int] = Field(0, description="网络")
    net_sub_number: Optional[int] = Field(0, description="网络")


class CloudResourcesCreate(BaseModel):
    user_id: Optional[int] = 1
    cpu: Optional[int] = 0
    mem: Optional[int] = 0
    volume: Optional[int] = 0
    volume_number: Optional[int] = 0
    net_number: Optional[int] = 0
    net_sub_number: Optional[int] = 0
    create_time: Optional[int] = None
    update_time: Optional[int] = None
    remark: Optional[str] = None
    resource: CResource


class CloudResourcesUpdate(CloudResourcesCreate):
    id: int
