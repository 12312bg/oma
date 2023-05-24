#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 挂载其他app
from fastapi import FastAPI

from config import settings

# Test接口文档配置
test = FastAPI(
    title='test11',
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url=settings.PROJECT_DIR,
)

# Admin接口文档配置
admin = FastAPI(
    title=settings.PROJECT_TITLE,
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url=settings.PROJECT_DIR,
)

# Teacher接口文档配置
teacher = FastAPI(
    title=settings.PROJECT_TITLE,
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url=settings.PROJECT_DIR,
)

# Student接口文档配置
student = FastAPI(
    title=settings.PROJECT_TITLE,
    description=settings.PROJECT_TITLE,
    version=settings.PROJECT_VERSION,
    docs_url=settings.PROJECT_DIR,
)


def register_app(app: FastAPI):
    """ 挂在app """
    app.mount("/test", test)
    app.mount("/admin", admin)
    app.mount("/teacher", teacher)
    app.mount("/student", student)
