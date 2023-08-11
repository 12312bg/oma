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
