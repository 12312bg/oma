#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : database
import re
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from typing import Generator
from contextlib import contextmanager
from sqlalchemy.pool import NullPool

# import pymysql

# pymysql.install_as_MySQLdb()

from core import settings

# 创建数据库引擎
# engine = create_engine(settings.DATABASE_URI, poolclass=NullPool, pool_size=500, pool_timeout=60,echo=False)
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
    db = SessionLocal()
    db.commit()
    return db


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


class MyDBManager2:
    def __init__(self):
        self.db = SessionLocal()

    def close(self):
        self.db.close()


@contextmanager
def get_db2():
    db_manager = MyDBManager2()
    try:
        yield db_manager.db
    finally:
        db_manager.close()
