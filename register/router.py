#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 注册路由
from fastapi import FastAPI, APIRouter

from core import settings
from register.app import test, zabbix, user
from apps.test.routers import test_routers
from apps.zabbix.routers import zabbix_router
from apps.user.routers import user_routers
# from apps.openstack.routers import openstack_routers
from apps.routers import sys_routers
from apps.prometheus.views import prometheus_router
from apps.cloud.routers import cloud_routers


def register_router(app: FastAPI):
    """ 注册路由 """

    user.include_router(user_routers, prefix='/api/v1')
    # user.include_router(openstack_routers, prefix='/api/v1')
    test.include_router(test_routers, prefix='/api/v1')
    zabbix.include_router(zabbix_router, prefix='/api/v1')

    app.include_router(user_routers, prefix="/api/v2")
    # app.include_router(openstack_routers, prefix="/api/v2")
    app.include_router(sys_routers, prefix="/api/v2")
    app.include_router(prometheus_router, prefix="/api/v2")
    app.include_router(cloud_routers, prefix="/api/v2")
