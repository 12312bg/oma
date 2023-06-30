#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : database

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from typing import Generator
from sqlalchemy.pool import NullPool

from core import settings
import pymysql
pymysql.install_as_MySQLdb()
# 创建数据库引擎
print(settings.DATABASE_URI)
engine = create_engine(settings.DATABASE_URI, poolclass=NullPool, echo=False)

# 创建数据库会话
SessionLocal = sessionmaker(bind=engine, autoflush=False)
# 声明基类
Base = declarative_base()


def get_dbs():
    return SessionLocal()


class MyDBManager:
    """ 操作数据库 """

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self.db

    def __exit__(self, exc_type, exc_value, traceback):
        self.db.close()


def get_db() -> Generator:
    """ 数据库连接对象 """
    with MyDBManager() as db:
        yield db

# def get_db():
#     try:
#         db = SessionLocal()
#         yield db
#     finally:
#         db.close()
