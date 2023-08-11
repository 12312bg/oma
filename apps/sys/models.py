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
from db.database import Base


class SysSeting(Base):
    __tablename__ = "sys_seting"
    id = Column(Integer, primary_key=True, index=True)


class SysDict(Base):
    __tablename__ = "sys_dict"
    id = Column(Integer, primary_key=True, index=True)
    lable = Column(String(300), comment="lable")
    value = Column(String(300), comment="value")
    title = Column(String(300), comment="title")
    create_time = Column(Integer, comment="创建时间")


class SysGlobal(Base):
    __tablename__ = "sys_global"
    id = Column(Integer, primary_key=True, index=True)
    login_logo = Column(String(300), comment="登录logo")
    index_logo = Column(String(300), comment="主页logo")
    favicon = Column(String(300), comment="主页logo")
    title = Column(String(300), comment="title")
    create_time = Column(Integer, comment="创建时间")


class SysLogs(Base):
    """操作日志"""
    __tablename__ = "sys_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户id")
    user_ip = Column(String(300), comment="Ip")
    code = Column(Integer, comment="code")
    instance = Column(Integer, comment="资源id")
    status = Column(String(300), comment="status")
    type = Column(String(300), comment="type")
    message = Column(String(300), comment="message")
    create_time = Column(Integer, comment="创建时间")
