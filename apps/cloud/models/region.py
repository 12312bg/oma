# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/3/4 10:55
@Function: 
@version :  1.0
@Desc    :  None
"""
import time
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from db.database import Base
from sqlalchemy.orm import relationship


class CloudZone(Base):
    __tablename__ = "cloud_zone"
    id = Column(Integer, primary_key=True, index=True)
    zone_uuid = Column(String(300), comment="zone_uuid")
    name = Column(String(300), comment="名称")
    cloud_id = Column(Integer, comment="cloud_id")
    status = Column(String(300), comment="状态")
    is_active = Column(Boolean, comment="是否激活")
    create_time = Column(Integer, comment="创建时间")
    remark = Column(String(320), comment='备注')
