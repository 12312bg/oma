# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  models.py
@time   :  2023/6/29  21:37
@version:  1.0
@Desc   :  None
"""
import time
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, INT
from sqlalchemy.orm import relationship
from db.database import Base


class CloudType(Base):
    __tablename__ = "cloud_type"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="name")
    type = Column(String(300), comment="type")
    status = Column(String(300), comment="status")
    is_disabled = Column(Integer, default=0, comment="是否禁用")
    icon = Column(String(300), comment="status")
    create_time = Column(Integer, comment="创建时间")


class Cloud(Base):
    __tablename__ = "cloud_info"
    id = Column(Integer, primary_key=True, index=True)
    cloud_name = Column(String(300), comment="云名称")
    cloud_user = Column(String(300), comment="云账号")
    cloud_pwd = Column(String(300), comment="云账号密码")
    cloud_project = Column(String(300), comment="云账号项目")
    sys_project = Column(Integer, default=0, comment="系统项目")
    domain = Column(String(300), default="Default", comment="所属域")
    status = Column(String(300), comment="status")
    is_active = Column(Boolean, default=1, comment="是否激活")
    is_disabled = Column(Integer, default=0, comment="是否禁用")
    url = Column(String(300), comment="认证地址")
    type = Column(String(300), comment="type")
    # type_id = Column(Integer,comment='关联id')
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="创建时间")
    rsync_titme = Column(Integer, comment="同步时间")
    type_id = Column(INT, ForeignKey('cloud_type.id', ondelete='SET NULL'), comment="关联id")
    cloud_type = relationship('CloudType', backref='cloud_type')


class CloudResources(Base):
    """资源"""
    __tablename__ = "cloud_resources"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    cpu = Column(Integer, comment="vcpu/核")
    mem = Column(Integer, comment="内存/G")
    volume = Column(Integer, comment="卷/G")
    volume_number = Column(Integer, comment="卷/个")
    net_number = Column(Integer, comment="网络/个")
    net_sub_number = Column(Integer, comment="子网/个")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')


class CloudActionLogs(Base):
    """操作日志"""
    __tablename__ = "cloud_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户id")
    user_ip = Column(String(300), comment="Ip")
    code = Column(Integer, comment="code")
    instance = Column(Integer, comment="资源id")
    status = Column(String(300), comment="status")
    type = Column(String(300), comment="type")
    message = Column(String(300), comment="message")
    create_time = Column(Integer, comment="创建时间")
