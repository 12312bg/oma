#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 注册路由
from fastapi import FastAPI, APIRouter

from core import settings
from register.app import test, zabbix, user
from apps.test.routers import test_routers
from apps.zabbix.routers import zabbix_router
from apps.user.views import user_router


def register_router(app: FastAPI):
    """ 注册路由 """
    # app.include_router(test_routers)
    test.include_router(test_routers)
    zabbix.include_router(zabbix_router)
    user.include_router(user_router)
