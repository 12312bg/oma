#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : user table
import time
import re
from sqlalchemy import Boolean, Column, Integer, String, BigInteger, ForeignKey
from sqlalchemy.orm import relationship, backref, DeclarativeBase
from db.database import Base


class Cluster(Base):
    __tablename__ = "cloud_clusters"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="平台名称")
    type = Column(Integer, default=0, comment="type 0:openstack")
    username = Column(String(300), comment="平台用户")
    password = Column(String(300), comment="平台密码")
    url = Column(String(300), comment="平台地址")
    icon = Column(String(300), comment="icon")
    img = Column(String(300), comment="图片地址")
    # project_name = Column(String(300), comment="项目")
    # domain_name = Column(String(300), default='Default', comment="域")
    status = Column(Integer, default=0, comment="状态")
    create_time = Column(Integer, comment="创建时间")
    remark = Column(String(320), comment='备注')


class OpenstackInstance(Base):
    """云主机"""
    __tablename__ = "openstack_instance"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="云主机名称")
    hostname = Column(String(300), comment="云主机名称")
    image_id = Column(String(300), comment="云主机镜像")
    flavor_id = Column(String(300), comment="云主机类型")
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
    instance_ip = Column(String(300), comment="ipv6_mac")
    instance_uuid = Column(String(300), comment="云主机UUID")
    status = Column(String(300), comment="云主机状态,ACTIVE,BUILD,ERROR,DELETED,STOPPED,PAUSED,RESCUED,SUSPENDED,HARD_REBOOT")
    task_state = Column(String(300), comment="任务状态")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')


class OpenstackImage(Base):
    """镜像"""
    __tablename__ = "openstack_image"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(320), comment="镜像名称")
    container_format = Column(String(320), comment="格式")
    disk_format = Column(String(320), comment="镜像格式")
    image_type = Column(String(320), comment="镜像类型")
    image_soure_value = Column(String(320), comment="镜像源")
    image_soure = Column(String(320), comment="镜像源类型")
    size = Column(BigInteger, comment="大小M")
    status = Column(String(320), comment="状态")
    visibility = Column(String(320), comment="可见性")
    url = Column(String(320), comment="镜像地址")
    os_type = Column(String(320), comment="系统类型")
    os_distro = Column(String(320), comment="系统")
    os_version = Column(String(320), comment="系统版本")
    hw_disk_bus = Column(String(320), comment="磁盘类型")
    hw_vif_model = Column(String(320), comment="网卡类型")
    hw_video_model = Column(String(320), comment="显卡类型")
    hw_firmware_type = Column(String(320), comment="固件类型")
    hw_cdrom_bus = Column(String(320), comment="光驱类型")
    hw_boot_menu = Column(Boolean, comment="是否显示启动菜单")
    hw_scsi_model = Column(String(320), comment="模式")
    hw_qemu_guest_agent = Column(String(320), comment="代理")
    user_id = Column(Integer, comment="用户ID")
    is_protected = Column(Boolean, default=False, comment="是否保护")
    image_uuid = Column(String(300), comment="镜像UUID")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')


class OpenstackNet(Base):
    """网络"""
    __tablename__ = "openstack_net"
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
    sub_net = relationship('OpenstackSubNet', backref='network_subnet', lazy='joined', cascade='save-update, delete')


class OpenstackSubNet(Base):
    """网络"""
    __tablename__ = "openstack_subnet"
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
    net_id = Column(Integer, ForeignKey('openstack_net.id'))
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    # network_subnet = relationship('OpenstackSubNet', backref='sub_net', lazy='joined', cascade='save-update, delete')


class OpenstackNetPorts(Base):
    """网络"""
    __tablename__ = "openstack_net_ports"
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


class OpenstackSnapshots(Base):
    __tablename__ = "openstack_snapshots"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="name")
    user_id = Column(Integer, comment="用户id")
    size = Column(Integer, comment="大小G")
    status = Column(String(300), comment="状态")
    is_forced = Column(Integer, default=0, comment="是否强制")
    type = Column(Integer, default=0, comment="类型")
    snapshot_uuid = Column(String(300), comment="snapshot_uuid")
    volume_uuid = Column(String(300), ForeignKey("openstack_volume.volume_uuid", ondelete="NO ACTION"), comment="volume_uuid")
    progress = Column(String(300), comment="name")
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    description = Column(String(300), comment="description")

    # snapshots_volume = relationship('OpenstackSnapshots', backref='volume_snapshots')


class OpenstackVolume(Base):
    """卷"""
    __tablename__ = "openstack_volume"
    id = Column(Integer, primary_key=True, index=True)
    volume_name = Column(String(300), comment="名称")
    user_id = Column(Integer, comment="用户ID")
    volume_type = Column(String(300), comment="类型")
    snapshot_id = Column(String(300), comment="快照id")
    volume_uuid = Column(String(300), unique=True, comment="卷UUID")
    instance_uuid = Column(String(300), comment="实例uuid")
    host = Column(String(300), comment="卷UUID")
    image_id = Column(String(300), comment="镜像id")
    device_name = Column(String(300), comment="状态")
    size = Column(Integer, comment="大小/G")
    is_bootable = Column(Boolean, comment="是否是启动项")
    status = Column(String(300), comment="状态")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    volume_snapshots = relationship('OpenstackSnapshots', backref='openstack_volume')


class OpenstackFlavor(Base):
    """类型"""
    __tablename__ = "openstack_flavor"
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


class OpenstackHost(Base):
    """网络"""
    __tablename__ = "openstack_host"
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


class OpenstackGroup(Base):
    __tablename__ = "openstack_group"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户ID")
    name = Column(String(300), comment="组名")
    group_uuid = Column(String(300), comment="uuid")
    create_time = Column(Integer, comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')


class OpenstackGroupRule(Base):
    __tablename__ = "openstack_group_rule"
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


class OpenstackResources(Base):
    """资源"""
    __tablename__ = "openstack_resources"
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


class NetworkNat(Base):
    """网络转发"""
    __tablename__ = "safe_network_nat"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300), comment="name")
    user_id = Column(Integer, comment="用户ID")
    dip = Column(String(300), comment="目标IP")
    dport = Column(String(300), comment="目标端口")
    internal_ip = Column(String(300), comment="内网IP")
    internal_port = Column(String(300), comment="内网IP端口")
    host_ip = Column(String(300), comment="转发管理IP")
    status = Column(String(300), comment="状态")
    token = Column(String(300), comment="状态")
    oidc_client_id = Column(String(300), comment="oidc_client_id")
    oidc_client_secret = Column(String(300), comment="oidc_client_secret")
    create_time = Column(Integer, comment="创建时间")
    remark = Column(String(320), comment='备注')


class OpenstackActionLogs(Base):
    """操作日志"""
    __tablename__ = "openstack_action_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, comment="用户id")
    user_ip = Column(String(300), comment="Ip")
    code = Column(Integer, comment="code")
    instance = Column(Integer, comment="资源id")
    status = Column(String(300), comment="status")
    type = Column(String(300), comment="type")
    message = Column(String(300), comment="message")
    create_time = Column(Integer, comment="创建时间")
