import time
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from db.database import Base
from sqlalchemy.orm import relationship


class CloudVolume(Base):
    """云卷"""
    __tablename__ = "cloud_volume"
    id = Column(Integer, primary_key=True, index=True)
    volume_name = Column(String(300), comment="名称")
    user_id = Column(Integer, comment="用户ID")
    volume_type = Column(String(300), comment="类型")
    snapshot_id = Column(String(300), comment="快照id")
    volume_uuid = Column(String(300), unique=True, comment="卷UUID")
    instance_uuid = Column(String(300), comment="实例uuid")
    host = Column(String(300), comment="卷UUID")
    image_uuid = Column(String(300), comment="镜像id")
    device_name = Column(String(300), comment="状态")
    size = Column(Integer, comment="大小/G")
    is_bootable = Column(Boolean, comment="是否是启动项")
    status = Column(String(300), comment="状态")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    volume_snapshots = relationship('CloudSnapshots', backref='cloud_volume')
    cloud_id = Column(Integer, comment="所属云")


class CloudSnapshots(Base):
    """云卷快照"""
    __tablename__ = "cloud_volume_snapshots"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="name")
    user_id = Column(Integer, comment="用户id")
    size = Column(Integer, comment="大小G")
    status = Column(String(300), comment="状态")
    is_forced = Column(Integer, default=0, comment="是否强制")
    type = Column(Integer, default=0, comment="类型")
    snapshot_uuid = Column(String(300), comment="snapshot_uuid")
    volume_uuid = Column(String(300), ForeignKey("cloud_volume.volume_uuid", ondelete="NO ACTION"), comment="volume_uuid")
    progress = Column(String(300), comment="name")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    description = Column(String(300), comment="description")
    cloud_id = Column(Integer, comment="所属云")
