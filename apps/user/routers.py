#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routers.py
@Time    :   2023/06/12 16:02:06
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''

from fastapi import APIRouter
from .views import user_router, role_router, menu_router, permission_router
from .login import login_router

user_routers = APIRouter()
user_routers.include_router(login_router)
user_routers.include_router(user_router)
user_routers.include_router(role_router)
user_routers.include_router(menu_router)
user_routers.include_router(permission_router)
