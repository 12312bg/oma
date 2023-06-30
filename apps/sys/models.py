# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  models.py
@time   :  2023/6/29  21:37
@version:  1.0
@Desc   :  None
"""
from sqlalchemy import Boolean, Column, Integer, String, DateTime, text, Table, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, backref

Base = declarative_base()


class SysSeting(Base):
    __tablename__ = "sys_seting"
    id = Column(Integer, primary_key=True, index=True)


class SysDict(Base):
    __tablename__ = "sys_dict"
    id = Column(Integer, primary_key=True, index=True)


class SysGlobal(Base):
    __tablename__ = "sys_global"
    id = Column(Integer, primary_key=True, index=True)
    lgoin_logo = Column(String(300), comment="登录logo")
    index_logo = Column(String(300), comment="主页logo")
    create_time = Column(Integer, comment="创建时间")


class SysLogs(Base):
    """操作日志"""
    __tablename__ = "sys_global"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户id")
    user_ip = Column(String(300), comment="Ip")
    status = Column(String(300), comment="status")
    type = Column(String(300), comment="type")
    message = Column(String(300), comment="message")
    create_time = Column(Integer, comment="创建时间")
