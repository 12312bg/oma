import time
from sqlalchemy import Column, Integer, String, BigInteger, Boolean
from db.database import Base


class CloudImage(Base):
    """镜像"""
    __tablename__ = "cloud_image"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(320), comment="镜像名称")
    container_format = Column(String(320), comment="格式")
    disk_format = Column(String(320), comment="镜像格式")
    image_type = Column(String(320), comment="镜像类型")
    image_source_value = Column(String(320), comment="镜像源")
    image_source = Column(String(320), comment="镜像源类型")
    size = Column(BigInteger, comment="大小M")
    min_size = Column(BigInteger, comment="大小M")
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
    create_time = Column(Integer, default=int(time.time()), comment="创建时间")
    update_time = Column(Integer, comment="更新时间")
    remark = Column(String(320), comment='备注')
    cloud_id = Column(Integer, comment="所属云")
