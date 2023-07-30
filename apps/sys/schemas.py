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
    lgoin_logo: Optional[str] = None
    index_logo: Optional[str] = None
    title: Optional[str] = None
    create_time: Optional[int] = int(time.time())
    file: UploadFile = File(None)


class SysGlobalUpdate(SysGlobalCreate):
    id: Optional[int]
