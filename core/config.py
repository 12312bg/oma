#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   config.py
@Time    :   2023/06/07 16:51:52
@Author  :   lian
@Version :   1.0
@Desc    :   配置文件
'''

import os
from typing import List
from pydantic import BaseSettings, AnyHttpUrl


class Settings(BaseSettings):
    # 接口文档
    PROJECT_TITLE: str = "oma"
    PROJECT_DESCRIPTION: str = "oma"
    PROJECT_VERSION: str = "1.0"
    PROJECT_DIR: str = "/docs"
    BASE_PATH = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    # 接口前缀
    API_STR: str = "/api/v1"
    # 路径
    AVATAE_PATH = os.path.join(BASE_PATH, 'static', 'avatar')
    LOGO_PATH = os.path.join(BASE_PATH, 'static', 'logos')
    IMAGE_PATH = os.path.join(BASE_PATH, 'static', 'image')
    TOOL_PATH = os.path.join(BASE_PATH, 'install')
    os.makedirs(TOOL_PATH, exist_ok=True)
    os.makedirs(AVATAE_PATH, exist_ok=True)
    os.makedirs(LOGO_PATH, exist_ok=True)
    os.makedirs(IMAGE_PATH, exist_ok=True)
    # 跨域请求
    CORS_ORIGINS: List[AnyHttpUrl] = [
        "http://localhost:4000",
    ]
    ALLOWED_CLIENT = ['172.16.6.12', '172.24.20.80']
    ALLOWED_HOST = ['172.16.6.12', '172.24.20.93']

    # token
    SECRET_KEY: str = 'c033c18f38fd50f848aea3acc99c7855376c1a8a3bed9e782f9a1044a3dbcea4'
    # 过期时间: 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    TOKEN_TYPE: str = 'Bearer'
    # cookie
    COOKIE_KEY: str = "sessionId"
    MD5_SALT: str = "9332kk8S2"
    COOKIE_MAX_AGE: int = 24 * 60 * 60
    # logs日志
    LOGGER_DIR: str = "logs"  # 日志文件夹名
    LOGGER_NAME: str = '{time:YYYY-MM-DD_HH-mm-ss}.log'  # 日志文件名 (时间格式)
    LOGGER_LEVEL: str = 'DEBUG'  # 日志等级: ['DEBUG' | 'INFO']
    LOGGER_ROTATION: str = "01:00"  # 日志分片: 按 时间段/文件大小 切分日志. 例如 ["500 MB" | "12:00" | "1 week"]
    LOGGER_RETENTION: str = "30 days"  # 日志保留的时间: 超出将删除最早的日志. 例如 ["1 days"]
    # 日志
    LOGGER_FOLDER: str = "logs"
    # 全局编码
    GLOBAL_ENCODING: str = 'utf-8'
    COOKIE_NOT_CHECK = ['/api/v1/instance/list1']


    # 数据库Mysql
    DATABASE_ECHO: bool = False
    # DATABASE_URI: str = "mysql+pymysql://bfdadmin:bfd123@172.16.12.20:3306/oma2?charset=utf8mb4"
    DATABASE_URI: str = "mysql+pymysql://root:Root123!@127.0.0.1:3307/oma?charset=utf8mb4"
    # zabbix 配置
    ZABBI_HOST: str = 'http://ops-zabbix.percent.cn/api_jsonrpc.php'
    ZABBI_USER: str = 'Admin'
    ZABBI_PWD: str = 'zabbix'

    # 是否区分大小写
    class Config:
        case_sensitive = True


# 初始化配置信息
settings = Settings()
