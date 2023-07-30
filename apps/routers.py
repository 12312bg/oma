# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  routers.py
@time   :  2023/7/5  15:21
@version:  1.0
@Desc   :  None
"""
from fastapi import APIRouter
from apps.sys.views import sys_router
sys_routers = APIRouter()
sys_routers.include_router(sys_router)