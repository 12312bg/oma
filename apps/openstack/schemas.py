#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   schemas.py
@Time    :   2023/06/09 11:19:10
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
import time
from typing import Optional, List, Any
from pydantic import BaseModel, Field, Required
from fastapi import UploadFile, File


class PageList(BaseModel):
    page: int = 1
    size: int = 10
    ip: Optional[str] = None
    user_name: Optional[str] = None
    name: Optional[str] = None
    volume_name: Optional[str] = None
    net_uuid: Optional[str] = None
    instance_uuid: Optional[str] = None
    snapshot_uuid: Optional[str] = None
    volume_uuid: Optional[str] = None


class DataDelete(BaseModel):
    id: Optional[int] = None
    ids: Optional[list] = None


class DataInfo(BaseModel):
    id: Optional[int] = None
    user_id: Optional[int] = 1


class NetDict(BaseModel):
    uuid: Optional[str]


class FlavorDict(BaseModel):
    vcpus: Optional[int]
    mem: Optional[int]
    os_disk: Optional[int]


class InstanceOsActive(BaseModel):
    id: Optional[int] = None
    ids: Optional[list]
    active: Optional[str]
    snapshot_name: Optional[str]
    flavor_uuid: Optional[str]
    image_uuid: Optional[str]
    image_id: Optional[str]


class InstanceUUID(BaseModel):
    instance_uuid: Optional[str]


class ClusterCreate(BaseModel):
    name: Optional[str] = Field(..., description="云平台名称")
    type: Optional[int] = Field(1, description="类型")
    username: Optional[str] = Field(..., description="用户")
    password: Optional[str] = Field(..., description="密码")
    url: Optional[str] = Field(..., description="地址")
    icon: Optional[str] = Field(None, description="图标")
    img: Optional[str] = Field(None, description="图片")
    status: Optional[int] = Field(1, description="用户ID")
    create_time: Optional[int] = Field(int(time.time()), description="用户ID")
    remark: Optional[str] = Field(None, description="备注")


class ClusterUpdate(BaseModel):
    id: int
    name: Optional[str] = Field(..., description="云平台名称")
    type: Optional[int] = Field(1, description="类型")
    username: Optional[str] = Field(..., description="用户")
    password: Optional[str] = Field(..., description="密码")
    url: Optional[str] = Field(..., description="地址")
    icon: Optional[str] = Field(None, description="图标")
    img: Optional[str] = Field(None, description="图片")
    status: Optional[int] = Field(1, description="用户ID")
    create_time: Optional[int] = Field(int(time.time()), description="用户ID")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackInstanceCreate(BaseModel):
    user_id: Optional[int] = Field(1, description="用户ID")
    name: Optional[str] = Field(None, description="实例名称")
    image_id: Optional[str] = Field(None, description="镜像ID")
    instance_uuid: Optional[str] = Field(None, description="云主机uuid")
    admin_password: Optional[str] = Field(None, description="云主机root密码")
    networks_ids: List[NetDict] = Field(None, description="网络")
    flavor_id: Optional[str] = Field(None, description="类型ID")
    ram: Optional[int] = Field(None, description="ram")
    vcpus: Optional[int] = Field(None, description="vcpus")
    disk: Optional[int] = Field(None, description="disk")
    status: Optional[int] = Field(None, description="状态")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    remark: Optional[str] = Field(None, description="备注")
    basicSetting: Optional[Any] = None
    netSetting: Optional[Any] = None
    systemSetting: Optional[Any] = None


class OpenstackInstanceUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(None, description="name")
    hostname: Optional[str] = Field(None, description="hostname")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackImageCreate(BaseModel):
    user_id: Optional[int] = Field(1, description="用户ID")
    name: Optional[str] = Field(..., description="镜像名称")
    file_path: Optional[str] = Field(None, description="镜像文件")
    image_uuid: Optional[str] = Field(None, description="image_uuid")
    disk_format: Optional[str] = Field('qcow2', description="格式")
    image_type: Optional[str] = Field('Image', description="类型")
    image_soure: Optional[str] = Field('Image', description="镜像源类型")
    image_soure_value: Optional[str] = Field('Image', description="镜像源")
    container_format: Optional[str] = Field('bare', description="格式")
    visibility: Optional[str] = Field("public", description="可见性")
    status: Optional[str] = Field(None, description="状态")
    url: Optional[str] = Field("", description="url")
    os_type: Optional[str] = Field("", description="系统类型")
    os_distro: Optional[str] = Field("", description="系统")
    os_version: Optional[str] = Field("", description="版本")
    hw_disk_bus: Optional[str] = Field("scsi", description="总线")
    hw_vif_model: Optional[str] = Field("virtio", description="网卡类型")
    hw_video_model: Optional[str] = Field("virtio", description="显卡类型")
    hw_firmware_type: Optional[str] = Field("bios", description="固件类型")
    hw_cdrom_bus: Optional[str] = Field("bios", description="光驱类型")
    hw_boot_menu: Optional[bool] = Field(False, description="是否显示启动菜单")
    hw_scsi_model: Optional[str] = Field("virtio-scsi", description="模式")
    hw_qemu_guest_agent: Optional[str] = Field("yes", description="代理")
    is_protected: Optional[bool] = Field(False, description="是否保护")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[str] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackImageUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(..., description="镜像名称")
    visibility: Optional[str] = Field("public", description="可见性")
    os_type: Optional[str] = Field(None, description="系统类型")
    os_distro: Optional[str] = Field(None, description="系统")
    os_version: Optional[str] = Field(None, description="版本")
    hw_disk_bus: Optional[str] = Field(None, description="总线")
    hw_vif_model: Optional[str] = Field(None, description="网卡类型")
    hw_video_model: Optional[str] = Field(None, description="显卡类型")
    hw_firmware_type: Optional[str] = Field(None, description="固件类型")
    hw_cdrom_bus: Optional[str] = Field(None, description="光驱类型")
    hw_boot_menu: Optional[bool] = Field(None, description="是否显示启动菜单")
    hw_scsi_model: Optional[str] = Field(None, description="模式")
    hw_qemu_guest_agent: Optional[str] = Field("yes", description="代理")
    is_protected: Optional[bool] = Field(False, description="是否保护")


class OpenstackSubNetCreate(BaseModel):
    user_id: Optional[int] = Field(1, description="用户ID")
    name: Optional[str] = Field('', description="名称")
    network_id: Optional[str] = Field(None, description="网络id")
    dns_nameservers: Optional[Any] = Field(None, description="Dns")
    subnet_is_pools: Optional[bool] = Field(None, description="是否禁用DHCP")
    gateway_ip: Optional[str] = Field(None, description="网关")
    subnet_is_gateway: Optional[bool] = Field(False, description="是否禁用网关")
    is_gateway_enabled: Optional[bool] = Field(False, description="是否禁用网关")
    ip_version: Optional[str] = Field(None, description="ip版本")
    allocation_pools: Optional[Any] = Field(None, description="dhcp池")
    cidr: Optional[str] = Field(None, description="网段")
    is_dhcp_enabled: Optional[int] = Field(False, description="是否开启dhcp")
    status: Optional[str] = Field('ACTIVE', description="状态")
    subnet_uuid: Optional[str] = Field(None, description="网络uuid")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[str] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackNetCreate(BaseModel):
    name: Optional[str] = Field(..., description="名称")
    is_admin_state_up: Optional[int] = Field(1, description="是否启用")
    is_shared: Optional[int] = Field(1, description="是否共享")
    mtu: Optional[int] = Field(1500, description="mtu")
    provider_network_type: Optional[str] = Field(None, description="类型")
    provider_physical_network: Optional[str] = Field(None, description="物理网卡")
    provider_segmentation_id: Optional[int] = Field(None, description="vlanid")
    status: Optional[str] = Field('ACTIVE', description="状态")
    user_id: Optional[int] = Field(1, description="用户ID")
    net_uuid: Optional[str] = Field(None, description="网络uuid")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")
    is_subnet: Optional[bool] = Field(None, description="是否创建子网")
    subnet_name: Optional[str] = Field(None, description="子网名称")
    subnet_mask: Optional[str] = Field(None, description="子网网络")
    subnet_ipversion: Optional[str] = Field(None, description="IP版本")
    subnet_gateway: Optional[str] = Field(None, description="网关地址")
    subnet_is_gateway: Optional[bool] = Field(False, description="是否禁用网关")
    subnet_is_pools: Optional[bool] = Field(None, description="是否禁用DHCP")
    subnet_pools: Optional[str] = Field(None, description="是否禁用DHCP")
    subnet_dns: Optional[str] = Field(None, description="DNS")
    subnet_route: Optional[str] = Field(None, description="路由")


class OpenstackNetUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(..., description="名称")
    is_admin_state_up: Optional[int] = Field(1, description="是否启用")
    is_shared: Optional[int] = Field(1, description="是否共享")
    provider_network_type: Optional[str] = Field(None, description="类型")
    provider_physical_network: Optional[str] = Field(None, description="物理网卡")
    provider_segmentation_id: Optional[int] = Field(None, description="vlanid")


class OpenstackSubNetUpdate(OpenstackSubNetCreate):
    id: Optional[int] = Field(..., description="ID")


class OpenstackNetPortCreate(BaseModel):
    name: Optional[str] = Field(None, description="名称")
    user_id: Optional[int] = Field(1, description="用户ID")
    port_type: Optional[str] = Field(None, description="port_type")
    subnet_uuid: Optional[str] = Field(None, description="subnet_uuid")
    ip: Optional[str] = Field(None, description="ip")
    allowed_address_pairs: Optional[str] = Field(None, description="allowed_address_pairs")
    binding_host_id: Optional[str] = Field(None, description="host")
    device_id: Optional[str] = Field(None, description="device_id")
    device_owner: Optional[str] = Field(None, description="device_owner")
    mac_address: Optional[str] = Field(None, description="mac_address")
    network_id: Optional[str] = Field(None, description="network_id")
    port_uuid: Optional[str] = Field(None, description="port_uuid")
    fixed_ips: Optional[Any] = Field(None, description="fixed_ips")
    status: Optional[str] = Field('ACTIVE', description="状态")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[str] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackNetPortUpdate(OpenstackNetPortCreate):
    id: Optional[int]


class OpnestackNetportAttach(BaseModel):
    id: Optional[int]
    instance_uuid: Optional[str] = None
    port_uuid: Optional[str] = None
    device_id: Optional[str] = None


class OpenstackVolumeCreate(BaseModel):
    dataDisk: Optional[list] = None
    user_id: Optional[int] = Field(1, description="用户ID")
    volume_name: Optional[str] = Field(None, description="卷名称")
    volume_uuid: Optional[str] = Field(None, description="卷uuid")
    volume_type: Optional[str] = Field(None, description="卷类型")
    snapshot_id: Optional[str] = Field(None, description="卷快照")
    host: Optional[str] = Field(None, description="卷主机")
    image_id: Optional[str] = Field(None, description="卷镜像id")
    device_name: Optional[str] = Field(None, description="卷盘符")
    size: Optional[int] = Field(None, description="卷大小")
    status: Optional[str] = Field('creating', description="状态")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class VolumeAttachment(BaseModel):
    instance_uuid: Optional[str] = Field(..., description="实例uuid")
    volume_uuid: Optional[str] = Field(..., description="卷uuid")
    device_name: Optional[str] = Field('/dev/sdb', description="盘符")


class VolumeActive(BaseModel):
    volume_uuid: Optional[str] = Field(..., description="卷uuid")
    instance_uuid: Optional[str] = Field(None, description="实例uuid")
    new_size: Optional[int] = Field(None, description="扩容大小")
    snapshot_name: Optional[str] = Field(None, description="快照name")


class OpenstackVolumeUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    user_id: Optional[int] = Field(None, description="用户ID")
    volume_uuid: Optional[str] = Field(None, description="卷uuid")
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[str] = Field(None, description="更新时间")
    remark: Optional[str] = Field(None, description="备注")
    dataDisk: Optional[list] = Field(None, description="备注")


class OpenstackHostCreate(BaseModel):
    name: Optional[str] = Field(..., description="主机名")
    os_user: Optional[str] = Field(..., description="主机用户")
    os_password: Optional[str] = Field(..., description="密码")
    status: Optional[str] = Field(1, description="密码")
    host_ip: Optional[str] = Field(..., description="ip")
    type: Optional[int] = Field(1, description="用户ID")
    ram_allocation_ratio: Optional[int] = Field(1, description="ram")
    cpu_allocation_ratio: Optional[int] = Field(1, description="cpu")
    user_id: Optional[int] = Field(None, description="用户ID")
    running_vms: Optional[int] = Field(default=0, description="用户ID")
    memory_size: Optional[int] = Field(default=0, description="内存")
    vcpus: Optional[int] = Field(default=0, description="cpu")
    local_disk_size: Optional[int] = Field(default=0, description="存储")
    host_uuid: Optional[str] = Field(None, description="卷uuid")
    ipmi_ip: Optional[str] = None
    ssh_port: Optional[int] = 22
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackHostUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(None, description="主机名")
    ipv4: Optional[str] = Field(None, description="ip")
    os_user: Optional[str] = Field(None, description="主机用户")
    os_password: Optional[str] = Field(None, description="密码")
    user_id: Optional[int] = Field(None, description="用户ID")
    host_uuid: Optional[str] = Field(None, description="卷uuid")
    ram_allocation_ratio: Optional[int] = Field(1, description="ram")
    cpu_allocation_ratio: Optional[int] = Field(1, description="cpu")
    ipmi_ip: Optional[str] = None
    ssh_port: Optional[int] = None
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackFlavorCreate(BaseModel):
    user_id: Optional[int] = Field(1, description="用户ID")
    name: Optional[str] = Field(None, description="名称")
    flavor_uuid: Optional[str] = Field(None, description="卷uuid")
    ram: Optional[int] = Field(None, description="内存")
    disk: Optional[int] = Field(None, description="硬盘")
    vcpus: Optional[int] = Field(None, description="cpu")
    status: Optional[str] = Field('ACTIVE', description="状态")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[str] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackFlavorUpdate(BaseModel):
    id: Optional[int] = Field(..., description="ID")
    name: Optional[str] = Field(None, description="名称")


class OpenstackResource(BaseModel):
    user_id: Optional[int] = Field(None, description="用户ID")
    cpu: Optional[int] = Field(0, description="cpu")
    mem: Optional[int] = Field(0, description="mem")
    volume: Optional[int] = Field(0, description="卷")
    net_number: Optional[int] = Field(0, description="网络")
    volume_number: Optional[int] = Field(0, description="网络")
    net_sub_number: Optional[int] = Field(0, description="网络")


class OpenstackResourcesCreate(BaseModel):
    user_id: Optional[int] = Field(None, description="用户ID")
    cpu: Optional[int] = Field(0, description="cpu")
    mem: Optional[int] = Field(0, description="mem")
    volume: Optional[int] = Field(0, description="卷")
    net_number: Optional[int] = Field(0, description="网络")
    volume_number: Optional[int] = Field(0, description="volume")
    net_sub_number: Optional[int] = Field(0, description="subnet")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")
    resource: OpenstackResource


class OpenstackResourcesUpdate(OpenstackResourcesCreate):
    id: Optional[int] = Field(None, description="ID")
    # user_id: Optional[int] = Field(None, description="用户ID")
    # create_time: Optional[int] = Field(None, description="创建时间")
    # update_time: Optional[int] = Field(None, description="更新时间")
    # remark: Optional[str] = Field(None, description="备注")


class OpenstackGroupCreate(BaseModel):
    name: Optional[str] = Field(..., description="组名称")
    user_id: Optional[int] = Field(1, description="用户ID")
    group_uuid: Optional[str] = Field(None, description="UUID")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackGroupUpdate(OpenstackGroupCreate):
    id: Optional[int] = Field(..., description="ID")


class OpenstackGroupRuleCreate(BaseModel):
    user_id: Optional[int] = Field(1, description="用户ID")
    direction: Optional[str] = Field(None, description="方向")
    protocol: Optional[str] = Field(None, description="协议")
    ethertype: Optional[str] = Field(None, description="以太网类型")
    port_range_max: Optional[int] = Field(None, description="端口")
    port_range_min: Optional[int] = Field(None, description="端口")
    remote_ip_prefix: Optional[str] = Field(None, description="IP前缀")
    remote_group_id: Optional[str] = Field(None, description="远程安全组")
    security_group_id: Optional[str] = Field(None, description="安全组")
    port: Optional[str] = Field(None, description="安全组")
    rule_uuid: Optional[str] = Field(None, description="rule_uuid")
    status: Optional[str] = Field('1', description="状态")
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackGroupRuleUpdate(OpenstackGroupCreate):
    id: Optional[int] = Field(..., description="ID")


class OpenstackNatCreate(BaseModel):
    name: Optional[str] = None
    dip: Optional[str] = Field(None, description="目标IP")
    dport: Optional[str] = Field(None, description="目标端口")
    internal_ip: Optional[str] = Field(None, description="内网IP")
    internal_port: Optional[str] = Field(None, description="内网IP端口")
    host_ip: Optional[str] = Field(None, description="转发管理IP")
    status: Optional[str] = Field('1', description="状态")
    user_id: Optional[int] = Field(1, description="用户ID")
    oidc_client_id: Optional[str] = None
    oidc_client_secret: Optional[str] = None
    create_time: Optional[int] = Field(int(time.time()), description="创建时间")
    update_time: Optional[int] = Field(int(time.time()), description="更新时间")
    remark: Optional[str] = Field(None, description="备注")


class OpenstackNatUpdate(OpenstackNatCreate):
    id: Optional[int] = Field(..., description="ID")


class OpenstackSnapshotsCreate(BaseModel):
    name: Optional[str] = None
    user_id: Optional[int] = Field(1, description="user_id")
    size: Optional[int] = Field(None, description="size")
    status: Optional[str] = None
    is_forced: Optional[int] = Field(None, description="is_forced")
    type: Optional[int] = Field(None, description="type")
    snapshot_uuid: Optional[str] = None
    volume_uuid: Optional[str] = None
    progress: Optional[str] = None
    create_time: Optional[int] = Field(int(time.time()), description="create_time")
    description: Optional[str] = None


class OpenstackSnapshotsUpdate(OpenstackSnapshotsCreate):
    id: Optional[int]
