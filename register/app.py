#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 挂载其他app
from fastapi import FastAPI
from register.cors import register_cors
from register.exception import register_exception
from register.middleware import register_middleware
from core import settings
# Test接口文档配置
test = FastAPI(
    title='test11',
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url='/test/docs',
)
# Admin接口文档配置
zabbix = FastAPI(
    title='zabbix',
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url='/docs',
)
# Admin接口文档配置
user = FastAPI(
    title=settings.PROJECT_TITLE,
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url='/docs',
)


def register_app(app: FastAPI):
    """ 挂在app """
    register_exception(user)
    app.mount("/zabbix", zabbix, name='zabbix')
    app.mount("/user", user)
