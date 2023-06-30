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


class DataDelete(BaseModel):
    id: Optional[int] = None


class DataInfo(BaseModel):
    id: Optional[int] = None
