#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : database
import re
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, mapped_column, relationship, Mapped, declared_attr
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
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# 声明基类
# Base = declarative_base()
class Base(DeclarativeBase):
    __table_args__ = {
        "mysql_engine": "InnoDB",  # MySQL引擎
        "mysql_charset": "utf8mb4",  # 设置表的字符集
        "mysql_collate": "utf8mb4_general_ci",  # 设置表的校对集
    }


def init_db(app):
    Base.metadata.create_all(bind=engine)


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
