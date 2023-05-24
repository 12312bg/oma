#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 配置文件
import os
from typing import List
from pydantic import BaseSettings, AnyHttpUrl


class Settings(BaseSettings):
    # 接口文档
    PROJECT_TITLE: str = "agent"
    PROJECT_DESCRIPTION: str = "agent"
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
    # SECRET_KEY: str = secrets.token_urlsafe(32)  # 加密密钥
    # 过期时间: 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    TOKEN_TYPE: str = 'Bearer'
    # 全局编码
    GLOBAL_ENCODING: str = 'utf-8'

    # 数据库Mysql
    DATABASE_ECHO: bool = False  # 数据库日志 (可看到创建表、表数据增删改查的信息)
    DATABASE_URI: str = "mysql+pymysql://bfdadmin:bfd123#@127.0.0.1:3306/ivdc?charset=utf8mb4"
    # 日志
    LOGGER_FOLDER: str = "logs"  # 文件夹名
    LOGGER_NAME: str = '{time:YYYY-MM-DD_HH-mm-ss}.log'  # 文件名 (时间格式)
    LOGGER_LEVEL: str = 'INFO'  # 等级: ['DEBUG' | 'INFO']
    # 按 时间段/文件大小 切分日志. 例如 ["500 MB" | "12:00" | "1 week"]
    LOGGER_ROTATION: str = "12:00"
    LOGGER_RETENTION: str = "7 days"  # 日志保留的时间, 超出将删除最早的日志. 例如 ["1 days"]

    # 是否区分大小写
    class Config:
        case_sensitive = True


# 初始化配置信息
settings = Settings()
