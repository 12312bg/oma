import time
from sqlalchemy import Column, Boolean, Integer, String, ForeignKey
from db.database import Base
from sqlalchemy.orm import relationship


class CloudNetwork(Base):
    """网络"""
    __tablename__ = "cloud_network"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="网络名称")
    is_admin_state_up = Column(Boolean, default=True, comment="是否启用")
    is_shared = Column(Boolean, default=True, comment="是否共享")
    mtu = Column(Integer, default=1500, comment="mtu")
    provider_network_type = Column(String(300), comment="网络类型")
    provider_physical_network = Column(String(300), comment="物理网卡")
    provider_segmentation_id = Column(Integer, comment='vlan id')
    status = Column(String(300), comment="状态")
    user_id = Column(Integer, comment="用户ID")
    net_uuid = Column(String(300), comment="网络UUID")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    sub_net = relationship('CloudSubNet', backref='network_subnet', lazy='joined', cascade='save-update, delete')
    cloud_id = Column(Integer, comment="所属云")


class CloudSubNet(Base):
    """网络"""
    __tablename__ = "cloud_subnet"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="网络名称")
    network_id = Column(String(300), comment="网络id")
    dns_nameservers = Column(String(300), comment="网络DNS")
    gateway_ip = Column(String(300), comment="网络网关")
    ip_version = Column(String(300), comment="ip版本")
    allocation_pools = Column(String(300), comment="dhcp池")
    cidr = Column(String(300), comment="网段")
    is_dhcp_enabled = Column(Boolean, default=True, comment="网段")
    is_gateway_enabled = Column(Boolean, default=True, comment="网段")
    status = Column(String(300), comment="状态")
    subnet_uuid = Column(String(300), comment="网络UUID")
    net_id = Column(Integer, ForeignKey('cloud_network.id'))
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")


class CloudNetPorts(Base):
    """网络端口"""
    __tablename__ = "cloud_net_ports"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="name")
    user_id = Column(Integer, comment="用户ID")
    allowed_address_pairs = Column(String(300), comment="允许IP地址")
    binding_host_id = Column(String(300), comment="主机名")
    device_id = Column(String(300), comment="实例uuid")
    instance_uuid = Column(String(300), comment="实例uuid")
    device_owner = Column(String(300), comment="device_owner")
    mac_address = Column(String(300), comment="mac_address")
    network_id = Column(String(300), comment="网络uuid")
    port_uuid = Column(String(300), comment="port_uuid")
    fixed_ips = Column(String(300), comment="fixed_ips")
    status = Column(String(300), comment="状态")
    port_type = Column(String(300), comment="port_type")
    subnet_uuid = Column(String(300), comment="subnet_uuid")
    ip = Column(String(300), comment="subnet_uuid")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")


class CloudNetGroup(Base):
    """网络安全组"""
    __tablename__ = "cloud_safe_group"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="组名")
    group_uuid = Column(String(300), comment="uuid")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")


class CloudGroupRule(Base):
    """网络安全规则"""
    __tablename__ = "cloud_group_rule"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1, comment="用户ID")
    direction = Column(String(300), comment="方向")
    protocol = Column(String(300), comment="协议")
    ethertype = Column(String(300), comment="以太网类型")
    port = Column(String(300), comment="端口范围")
    port_range_min = Column(Integer, comment="port_range_min")
    port_range_max = Column(Integer, comment="port_range_max")
    remote_ip_prefix = Column(String(300), comment="远端IP前缀")
    remote_group_id = Column(String(300), default=1, comment="组id")
    status = Column(String(300), comment="状态")
    security_group_id = Column(String(300), comment="安全组uuid")
    rule_uuid = Column(String(300), comment="rule uuid")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")
