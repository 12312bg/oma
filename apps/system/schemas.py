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
from fastapi import UploadFile, File


class PageList(BaseModel):
    page: int = 1
    size: int = 10
    type: Optional[str] = None
    instance: Optional[str] = None


class DataDelete(BaseModel):
    id: Optional[int] = None
    ids: Optional[list] = []


class DataInfo(BaseModel):
    id: Optional[int] = None


class SysLogsCreate(BaseModel):
    user_id: Optional[int] = None
    user_ip: Optional[str] = None
    status: Optional[int] = None
    type: Optional[str] = None
    message: Optional[str] = None
    create_time: Optional[int] = None


class SysLogsUpdate(SysLogsCreate):
    id: Optional[int] = None


class SysGlobalCreate(BaseModel):
    title: Optional[str] = None
    create_time: Optional[int] = int(time.time())


class SysGlobalUpdate(SysGlobalCreate):
    id: Optional[int]


class SysDictThemeCreate(BaseModel):
    title: Optional[str] = None
    key: Optional[str] = None
    status: Optional[str] = None
    create_time: Optional[int] = None
    update_time: Optional[int] = None
    desc: Optional[str] = None


class SysDictThemeUpdate(SysDictThemeCreate):
    id: int


class SysDictTitleCreate(BaseModel):
    label: Optional[str] = None
    value: Optional[str] = None
    status: Optional[str] = None
    is_default: Optional[int] = None
    is_disabled: Optional[int] = None
    create_time: Optional[int] = None
    update_time: Optional[int] = None
    desc: Optional[str] = None
    theme_id: Optional[str] = None


class SysDictTitleUpdate(SysDictTitleCreate):
    id: int


class ProjectCreate(BaseModel):
    name: Optional[str] = None
    is_active: Optional[int] = None
    code: Optional[str] = None
    project_uuid: Optional[str] = None
    region_uuid: Optional[str] = None
    cloud_id: Optional[int] = None
    status: Optional[str] = None
    create_time: Optional[int] = None


class ProjectUpdate(ProjectCreate):
    id: int


class RegionCreate(BaseModel):
    name: Optional[str] = None
    region_uuid: Optional[str] = None
    cloud_id: Optional[int] = None
    status: Optional[str] = None
    create_time: Optional[int] = None


class RegionUpdate(RegionCreate):
    id: int
