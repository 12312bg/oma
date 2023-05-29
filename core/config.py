#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 配置文件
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

    # 跨域请求
    CORS_ORIGINS: List[AnyHttpUrl] = [
        "http://localhost:8081",

    ]
    ALLOWED_CLIENT = ['172.16.6.12', '172.24.20.80']
    ALLOWED_HOST = ['172.16.6.12', '172.24.20.93']
    # token
    SECRET_KEY: str = 'c033c18f38fd50f848aea3acc99c7855376c1a8a3bed9e782f9a1044a3dbcea4'
    # 过期时间: 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    TOKEN_TYPE: str = 'Bearer'
    # 全局编码
    GLOBAL_ENCODING: str = 'utf-8'

    # 数据库Mysql
    DATABASE_ECHO: bool = False
    DATABASE_URI: str = "mysql+pymysql://bfdadmin:bfd123#@127.0.0.1:3306/ivdc?charset=utf8mb4"
    # 日志
    LOGGER_FOLDER: str = "logs"
    LOGGER_NAME: str = '{time:YYYY-MM-DD_HH-mm-ss}.log'
    LOGGER_LEVEL: str = 'INFO'

    LOGGER_ROTATION: str = "12:00"
    LOGGER_RETENTION: str = "7 days"

    # 是否区分大小写
    class Config:
        case_sensitive = True


# 初始化配置信息
settings = Settings()
