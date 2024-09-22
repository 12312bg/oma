import time
from sqlalchemy import Column, Integer, String
from db.database import Base


class CloudHost(Base):
    """网络"""
    __tablename__ = "cloud_host"
    id = Column(Integer, primary_key=True, index=True)
    vendor = Column(String(300), comment="cpu类型")
    host_ip = Column(String(300), comment="cpu类型")
    hypervisor_type = Column(String(300), comment="cpu类型")
    name = Column(String(300), comment="主机名显示")
    hostname = Column(String(300), comment="主机名")
    status = Column(String(300), default='enabled', comment="状态")
    ipv4 = Column(String(300), comment="ipv4")
    ipv6 = Column(String(300), comment="ipv6")
    disk_available = Column(Integer, comment="disk_available")
    local_disk_used = Column(Integer, comment="local_disk_used")
    local_disk_size = Column(Integer, comment="local_disk_size")
    local_disk_free = Column(Integer, comment="local_disk_free")
    memory_used = Column(Integer, comment="memory_used")
    memory_size = Column(Integer, comment="memory_size")
    memory_free = Column(Integer, comment="memory_free")
    running_vms = Column(Integer, comment="running_vms")
    vcpus_used = Column(Integer, comment="vcpus_used")
    vcpus = Column(Integer, comment="vcpus")
    cpu_allocation_ratio = Column(Integer, default=1, comment="cpu_allocation_ratio")
    ram_allocation_ratio = Column(Integer, default=1, comment="ram_allocation_ratio")
    os_user = Column(String(300), comment="系统用户")
    os_password = Column(String(300), comment="密码")
    sn = Column(String(300), comment="sn")
    type = Column(Integer, default=1, comment="状态")
    user_id = Column(Integer, comment="用户ID")
    ssh_port = Column(Integer, comment="ssh_port")
    host_uuid = Column(String(300), comment="宿主机UUID")
    ipmi_ip = Column(String(300), comment="宿主机UUID")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")
    zone_uuid = Column(String(320), comment="zone_uuid")
