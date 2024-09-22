# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  models.py
@time   :  2023/6/29  21:37
@version:  1.0
@Desc   :  None
"""
import time
from sqlalchemy import Boolean, Column, Integer, String, DateTime, text, Table, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, backref
from db.database import Base


class SysSeting(Base):
    __tablename__ = "sys_seting"
    id = Column(Integer, primary_key=True, index=True)


class SysDictTheme(Base):
    __tablename__ = "sys_dict_theme"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(300), comment="title")
    key = Column(String(300), index=True, nullable=True, comment="唯一标识")
    status = Column(String(300), default='success', comment="状态")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    desc = Column(String(300), comment="描述|备注")
    labels = relationship('SysDictTitle', backref="theme", lazy='joined', cascade='all, delete')


class SysDictTitle(Base):
    __tablename__ = "sys_dict_data"
    id = Column(Integer, primary_key=True, index=True)
    label = Column(String(300), comment="label")
    value = Column(String(300), comment="value")
    status = Column(String(300), comment="状态")
    is_default = Column(Integer, default=0, comment="是否默认")
    is_disabled = Column(Integer, default=0, comment="是否禁用")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    desc = Column(String(300), comment="描述|备注")
    theme_id = Column(Integer, ForeignKey('sys_dict_theme.id'), comment='主题ID')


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


class Region(Base):
    """区域"""
    __tablename__ = "cloud_region"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="label")
    region_uuid = Column(String(300), comment="region_uuid")
    cloud_id = Column(Integer, comment="cloud_id")
    status = Column(String(300), comment="status")
    create_time = Column(Integer, comment="创建时间")


class Project(Base):
    __tablename__ = "cloud_project"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="label")
    is_active = Column(Boolean, comment="是否激活")
    code = Column(String(300), comment="label")
    project_uuid = Column(String(300), comment="project_uuid")
    region_uuid = Column(String(300), comment="region_uuid")
    cloud_id = Column(Integer, comment="cloud_id")
    status = Column(String(300), comment="status")
    create_time = Column(Integer, comment="创建时间")
