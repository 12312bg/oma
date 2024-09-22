import time
from sqlalchemy import Column, Integer, String
from db.database import Base


class CloudInstance(Base):
    """云主机"""
    __tablename__ = "cloud_instance"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="云主机名称")
    hostname = Column(String(300), comment="云主机名称")
    image_uuid = Column(String(300), comment="云主机镜像")
    flavor_uuid = Column(String(300), comment="云主机类型")
    flavor_name = Column(String(300), comment="云主机类型")
    ram = Column(Integer, comment="ram")
    vcpus = Column(Integer, comment="vcpus")
    disk = Column(Integer, comment="disk")
    availability_zone = Column(String(300), comment="云主机域")
    compute_host = Column(String(300), comment="宿主机")
    networks_ids = Column(String(300), comment="云主机网络")
    networks_names = Column(String(300), comment="云主机网络")
    host_id = Column(String(300), comment="云主机主机")
    instance_name = Column(String(300), comment="云主机kvm")
    admin_password = Column(String(300), comment="云主机密码")
    power_state = Column(String(300), comment="云主机密码")
    ipv4 = Column(String(300), comment="ipv4")
    ipv6 = Column(String(300), comment="ipv6")
    ipv4_mac = Column(String(300), comment="ipv4_mac")
    ipv6_mac = Column(String(300), comment="ipv6_mac")
    instance_ip = Column(String(300), comment="ip")
    host_uuid = Column(String(300), comment="宿主机UUID")
    instance_uuid = Column(String(300), comment="云主机UUID")
    status = Column(String(300), comment="云主机状态,ACTIVE,BUILD,ERROR,DELETED,STOPPED,PAUSED,RESCUED,SUSPENDED,HARD_REBOOT")
    task_state = Column(String(300), comment="任务状态")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")
