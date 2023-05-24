#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 注册路由
from fastapi import FastAPI, APIRouter

from config import settings
from register.app import test
from apps.test.routers import test_routers


def register_router(app: FastAPI):
    """ 注册路由 """
    app.include_router(test_routers, prefix='/ttt')
    test.include_router(test_routers)
