import time
from sqlalchemy import Column, Integer, String, Boolean
from db.database import Base


class CloudFlavor(Base):
    """类型"""
    __tablename__ = "cloud_flavor"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="套餐名称")
    flavor_uuid = Column(String(300), comment="套餐UUID")
    ram = Column(Integer, comment="ram")
    vcpus = Column(Integer, comment="vcpus")
    disk = Column(Integer, comment="disk")
    is_shared = Column(Boolean, default=True, comment="是否共享")
    is_disabled = Column(Boolean, default=True, comment="是否共享")
    status = Column(String(300), comment="状态")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")
