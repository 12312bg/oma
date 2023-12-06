/*
 Navicat Premium Data Transfer

 Source Server         : 172.16.12.20
 Source Server Type    : MySQL
 Source Server Version : 50744
 Source Host           : 172.16.12.20:3306
 Source Schema         : cloud

 Target Server Type    : MySQL
 Target Server Version : 50744
 File Encoding         : 65001

 Date: 06/12/2023 14:46:15
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for alembic_version
-- ----------------------------
DROP TABLE IF EXISTS `alembic_version`;
CREATE TABLE `alembic_version`  (
  `version_num` varchar(32) CHARACTER SET utf8 COLLATE utf8_bin NOT NULL,
  PRIMARY KEY (`version_num`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_bin ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for cloud_clusters
-- ----------------------------
DROP TABLE IF EXISTS `cloud_clusters`;
CREATE TABLE `cloud_clusters`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '平台名称',
  `type` int(11) NULL DEFAULT NULL COMMENT 'type 0:openstack',
  `username` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '平台用户',
  `password` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '平台密码',
  `url` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '平台地址',
  `icon` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'icon',
  `img` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '图片地址',
  `status` int(11) NULL DEFAULT NULL COMMENT '状态',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_cloud_clusters_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_action_logs
-- ----------------------------
DROP TABLE IF EXISTS `openstack_action_logs`;
CREATE TABLE `openstack_action_logs`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户id',
  `user_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'Ip',
  `code` int(11) NULL DEFAULT NULL COMMENT 'code',
  `instance` int(11) NULL DEFAULT NULL COMMENT '资源id',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'status',
  `type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'type',
  `message` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'message',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_action_logs_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_flavor
-- ----------------------------
DROP TABLE IF EXISTS `openstack_flavor`;
CREATE TABLE `openstack_flavor`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `flavor_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '套餐UUID',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `ram` int(11) NULL DEFAULT NULL COMMENT 'ram',
  `vcpus` int(11) NULL DEFAULT NULL COMMENT 'vcpus',
  `disk` int(11) NULL DEFAULT NULL COMMENT 'disk',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '套餐名称',
  `is_shared` tinyint(1) NULL DEFAULT NULL COMMENT '是否共享',
  `is_disabled` tinyint(1) NULL DEFAULT NULL COMMENT '是否共享',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_flavor_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_group
-- ----------------------------
DROP TABLE IF EXISTS `openstack_group`;
CREATE TABLE `openstack_group`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '组名',
  `group_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'uuid',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_group_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_group_rule
-- ----------------------------
DROP TABLE IF EXISTS `openstack_group_rule`;
CREATE TABLE `openstack_group_rule`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `direction` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '方向',
  `protocol` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '协议',
  `ethertype` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '以太网类型',
  `port` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '端口范围',
  `port_range_min` int(11) NULL DEFAULT NULL COMMENT 'port_range_min',
  `port_range_max` int(11) NULL DEFAULT NULL COMMENT 'port_range_max',
  `remote_ip_prefix` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '远端IP前缀',
  `remote_group_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '组id',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `security_group_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '安全组uuid',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `rule_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'rule uuid',
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_group_rule_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_host
-- ----------------------------
DROP TABLE IF EXISTS `openstack_host`;
CREATE TABLE `openstack_host`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `host_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '宿主机UUID',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `ipv4` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv4',
  `ipv6` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv6',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '主机名',
  `sn` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'sn',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `os_user` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '系统用户',
  `os_password` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '密码',
  `type` int(11) NULL DEFAULT NULL COMMENT '状态',
  `vendor` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'cpu类型',
  `host_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'cpu类型',
  `hypervisor_type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'cpu类型',
  `disk_available` int(11) NULL DEFAULT NULL COMMENT 'disk_available',
  `local_disk_used` int(11) NULL DEFAULT NULL COMMENT 'local_disk_used',
  `local_disk_size` int(11) NULL DEFAULT NULL COMMENT 'local_disk_size',
  `local_disk_free` int(11) NULL DEFAULT NULL COMMENT 'local_disk_free',
  `memory_used` int(11) NULL DEFAULT NULL COMMENT 'memory_used',
  `memory_size` int(11) NULL DEFAULT NULL COMMENT 'memory_size',
  `memory_free` int(11) NULL DEFAULT NULL COMMENT 'memory_free',
  `running_vms` int(11) NULL DEFAULT NULL COMMENT 'running_vms',
  `vcpus_used` int(11) NULL DEFAULT NULL COMMENT 'vcpus_used',
  `vcpus` int(11) NULL DEFAULT NULL COMMENT 'vcpus',
  `cpu_allocation_ratio` int(11) NULL DEFAULT 1 COMMENT 'cpu_allocation_ratio',
  `ram_allocation_ratio` int(11) NULL DEFAULT 1 COMMENT 'ram_allocation_ratio',
  `ipmi_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '宿主机UUID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_host_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_image
-- ----------------------------
DROP TABLE IF EXISTS `openstack_image`;
CREATE TABLE `openstack_image`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像名称',
  `container_format` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '格式',
  `disk_format` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像格式',
  `size` bigint(110) NULL DEFAULT NULL COMMENT '大小M',
  `status` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `visibility` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '可见性',
  `url` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像地址',
  `os_distro` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '系统',
  `os_version` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '系统版本',
  `hw_disk_bus` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '磁盘类型',
  `hw_scsi_model` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '模式',
  `hw_qemu_guest_agent` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '代理',
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `image_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像UUID',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `os_type` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '系统类型',
  `hw_vif_model` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网卡类型',
  `hw_video_model` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '显卡类型',
  `hw_firmware_type` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '固件类型',
  `hw_cdrom_bus` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '光驱类型',
  `hw_boot_menu` tinyint(1) NULL DEFAULT NULL COMMENT '是否显示启动菜单',
  `image_type` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像类型',
  `image_soure_value` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像源',
  `image_soure` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像源类型',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_image_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_instance
-- ----------------------------
DROP TABLE IF EXISTS `openstack_instance`;
CREATE TABLE `openstack_instance`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `image_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机镜像',
  `flavor_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机类型',
  `networks_ids` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机网络',
  `host_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机主机',
  `instance_name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机kvm',
  `admin_password` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机密码',
  `power_state` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机密码',
  `ipv4` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv4',
  `ipv6` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv6',
  `ipv4_mac` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv4_mac',
  `ipv6_mac` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv6_mac',
  `instance_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机UUID',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机状态,ACTIVE,BUILD,ERROR,DELETED,STOPPED,PAUSED,RESCUED,SUSPENDED,HARD_REBOOT',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `ram` int(11) NULL DEFAULT NULL COMMENT 'ram',
  `disk` int(11) NULL DEFAULT NULL COMMENT 'disk',
  `vcpus` int(11) NULL DEFAULT NULL COMMENT 'vcpus',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机名称',
  `hostname` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机名称',
  `flavor_name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机类型',
  `networks_names` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机网络',
  `availability_zone` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '云主机域',
  `compute_host` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '宿主机',
  `task_state` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '任务状态',
  `instance_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ipv6_mac',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_instance_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_net
-- ----------------------------
DROP TABLE IF EXISTS `openstack_net`;
CREATE TABLE `openstack_net`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络名称',
  `is_admin_state_up` tinyint(1) NULL DEFAULT NULL COMMENT '是否启用',
  `is_shared` tinyint(1) NULL DEFAULT NULL COMMENT '是否共享',
  `mtu` int(11) NULL DEFAULT NULL COMMENT 'mtu',
  `provider_network_type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络类型',
  `provider_physical_network` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '物理网卡',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `net_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络UUID',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `provider_segmentation_id` int(11) NULL DEFAULT NULL COMMENT 'vlan id',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_net_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 53 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of openstack_net
-- ----------------------------
INSERT INTO `openstack_net` VALUES (52, 'test', 1, 1, 1500, 'flat', 'physnet1', 'ACTIVE', 1, '3bbe0749-c579-47d8-a4ad-45aea4c36e98', 1692922959, 1692872872, NULL, NULL);

-- ----------------------------
-- Table structure for openstack_net_ports
-- ----------------------------
DROP TABLE IF EXISTS `openstack_net_ports`;
CREATE TABLE `openstack_net_ports`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'name',
  `allowed_address_pairs` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '允许IP地址',
  `binding_host_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '主机名',
  `device_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '实例uuid',
  `device_owner` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'device_owner',
  `mac_address` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'mac_address',
  `network_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络uuid',
  `port_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'port_uuid',
  `fixed_ips` text CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL COMMENT 'fixed_ips',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `subnet_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'subnet_uuid',
  `ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'subnet_uuid',
  `port_type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'port_type',
  `instance_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '实例uuid',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_net_ports_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_resources
-- ----------------------------
DROP TABLE IF EXISTS `openstack_resources`;
CREATE TABLE `openstack_resources`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `cpu` int(11) NULL DEFAULT NULL COMMENT 'vcpu/核',
  `mem` int(11) NULL DEFAULT NULL COMMENT '内存/G',
  `volume` int(11) NULL DEFAULT NULL COMMENT '卷/G',
  `net_number` int(11) NULL DEFAULT NULL COMMENT '网络/个',
  `net_sub_number` int(11) NULL DEFAULT NULL COMMENT '子网/个',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `volume_number` int(11) NULL DEFAULT NULL COMMENT '卷/个',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_resources_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of openstack_resources
-- ----------------------------
INSERT INTO `openstack_resources` VALUES (1, 1, 0, 0, 0, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `openstack_resources` VALUES (2, 1, 0, 0, 0, NULL, NULL, NULL, NULL, NULL, NULL);
INSERT INTO `openstack_resources` VALUES (3, 40, 0, 0, 1, NULL, NULL, 1701842937, NULL, NULL, 1);

-- ----------------------------
-- Table structure for openstack_subnet
-- ----------------------------
DROP TABLE IF EXISTS `openstack_subnet`;
CREATE TABLE `openstack_subnet`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络名称',
  `network_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络id',
  `dns_nameservers` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络DNS',
  `gateway_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络网关',
  `ip_version` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'ip版本',
  `allocation_pools` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'dhcp池',
  `cidr` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网段',
  `is_dhcp_enabled` tinyint(1) NULL DEFAULT NULL COMMENT '网段',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `subnet_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '网络UUID',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `is_gateway_enabled` tinyint(1) NULL DEFAULT NULL COMMENT '网段',
  `net_id` int(11) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_subnet_id`(`id`) USING BTREE,
  INDEX `net_id`(`net_id`) USING BTREE,
  CONSTRAINT `openstack_subnet_ibfk_1` FOREIGN KEY (`net_id`) REFERENCES `openstack_net` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for openstack_volume
-- ----------------------------
DROP TABLE IF EXISTS `openstack_volume`;
CREATE TABLE `openstack_volume`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `volume_name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '名称',
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `volume_type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '类型',
  `snapshot_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '快照id',
  `volume_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '卷UUID',
  `instance_uuid` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '实例uuid',
  `host` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '卷UUID',
  `image_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '镜像id',
  `device_name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `size` int(11) NULL DEFAULT NULL COMMENT '大小/G',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `is_bootable` tinyint(1) NULL DEFAULT NULL COMMENT '是否是启动项',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_openstack_volume_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for rbac_menu
-- ----------------------------
DROP TABLE IF EXISTS `rbac_menu`;
CREATE TABLE `rbac_menu`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '菜单名',
  `icon` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '图标',
  `view_path` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '链接地址',
  `is_frame` int(11) NULL DEFAULT NULL COMMENT '是否外部菜单,外连接',
  `is_cache` int(11) NULL DEFAULT NULL COMMENT '是否缓存',
  `visible` int(11) NULL DEFAULT NULL COMMENT '是否显示',
  `spread` int(11) NULL DEFAULT NULL COMMENT '展开',
  `hidden` int(11) NULL DEFAULT NULL COMMENT '是否隐藏',
  `status` int(11) NULL DEFAULT NULL COMMENT '状态',
  `sort` int(11) NULL DEFAULT NULL COMMENT '显示顺序',
  `type` int(11) NULL DEFAULT NULL COMMENT '菜单类型',
  `component` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '组件路径',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `api_url` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'api_url地址',
  `web_url` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'web_url地址',
  `title` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '路由名称',
  `pid` int(11) NULL DEFAULT 0 COMMENT '父菜单',
  `redirect` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '路由名称',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_rbac_menu_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 134 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_menu
-- ----------------------------
INSERT INTO `rbac_menu` VALUES (11, 'ExampleDialog', 'ep:management', NULL, 0, 1, 1, 0, 0, 0, 2, 1, 'views/Example/Dialog/ExampleDialog', 1689250898, NULL, NULL, 'example-dialog', '菜单列表1', 10, '');
INSERT INTO `rbac_menu` VALUES (14, 'menu', 'ph:users-three', NULL, 0, 0, 1, 0, 0, 0, 2, 0, '#', 1689250898, NULL, NULL, '/user', '用户管理', 0, '/user/menu/list');
INSERT INTO `rbac_menu` VALUES (20, 'ExamplePaginationTable', 'ep:mostly-cloudy', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/Example/Page/PaginationTable', 1689481266, NULL, NULL, 'PaginationTable', '有分页的table', 10, NULL);
INSERT INTO `rbac_menu` VALUES (21, 'ExampleTreeTable', 'ep:promotion', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/Example/Page/TreeTable', 1689481266, NULL, NULL, 'example-tree-table', '详情是新页面table', 10, NULL);
INSERT INTO `rbac_menu` VALUES (22, 'ExampleAdd', NULL, NULL, 0, 1, 1, 0, 1, 0, 0, 1, 'views/Example/Page/ExampleAdd', 1689481266, NULL, NULL, 'example-add', '新增', 10, NULL);
INSERT INTO `rbac_menu` VALUES (23, 'ExampleEdit', NULL, NULL, 0, 1, 1, 0, 1, 0, 0, 1, 'views/Example/Page/ExampleEdit', 1689481266, NULL, NULL, 'example-edit', '编辑', 10, NULL);
INSERT INTO `rbac_menu` VALUES (24, 'ExampleDetail', NULL, NULL, 0, 1, 1, 0, 1, 0, 0, 1, 'views/Example/Page/ExampleDetail', 1689481266, NULL, NULL, 'example-detail', '详情', 10, NULL);
INSERT INTO `rbac_menu` VALUES (25, 'sys', 'ep:setting', NULL, 0, 1, 1, 0, 0, 0, 6, 0, '#', 1689532424, NULL, NULL, '/sys', '系统管理', 0, '/sys/setting');
INSERT INTO `rbac_menu` VALUES (26, 'setting.list', 'ep:setting', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/sys/setting/index', 1689532424, NULL, NULL, 'setting/list', '系统配置', 25, NULL);
INSERT INTO `rbac_menu` VALUES (27, 'vms', 'tabler:cloud', NULL, 0, 1, 1, 0, 0, 0, 3, 0, '#', 1689532424, NULL, NULL, '/vms', '云主机管理', 0, '/vms/instance/list');
INSERT INTO `rbac_menu` VALUES (29, 'cluster', 'eos-icons:cluster-outlined', NULL, 0, 1, 1, 0, 0, 0, 4, 0, '#', 1689532424, NULL, NULL, '/cluster', '集群管理', 0, '/cluster/host/list');
INSERT INTO `rbac_menu` VALUES (30, 'host.list', 'clarity:host-solid-badged', NULL, 0, 1, 1, 0, 0, 0, 2, 1, 'views/cluster/host/index', 1689532424, NULL, NULL, 'host/list', '主机列表', 29, NULL);
INSERT INTO `rbac_menu` VALUES (32, 'sys.logs.list', 'ep:service', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/sys/logs/index', 1689532424, NULL, NULL, 'logs/list', '日志管理', 25, NULL);
INSERT INTO `rbac_menu` VALUES (36, 'network', 'mingcute:safety-certificate-line', NULL, 0, 1, 1, 0, 0, 0, 5, 0, '#', 1689532424, NULL, NULL, '/network', '网络安全', 0, '/network/group/list');
INSERT INTO `rbac_menu` VALUES (37, 'group.list', 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/netsafe/group/index', 1689532424, NULL, NULL, 'group/list', '网络策略', 36, NULL);
INSERT INTO `rbac_menu` VALUES (38, 'safe.nat.list', 'ep:promotion', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/netsafe/nats/index', 1689532424, NULL, NULL, 'nat/list', '网络转发', 36, NULL);
INSERT INTO `rbac_menu` VALUES (39, 'cloud.index', 'ep:mostly-cloudy', NULL, 0, 1, 1, 0, 0, 0, 1, 1, 'views/cluster/cloud/index', 1689911333, NULL, NULL, 'cloud/list', '集群列表', 29, NULL);
INSERT INTO `rbac_menu` VALUES (41, 'sgr', 'ep:setting', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'grgr', 1689945816, NULL, NULL, '2gr', 'ss', 10, NULL);
INSERT INTO `rbac_menu` VALUES (42, 'vms.instance:list', 'ep:list', NULL, 0, 1, 1, 0, 0, 0, 1, 1, 'views/openstack/instances/index', 1690026937, NULL, NULL, 'instances/list', '云主机列表', 27, NULL);
INSERT INTO `rbac_menu` VALUES (43, 'rbc.user.list', 'ep:avatar', NULL, 0, 1, 1, 0, 0, 0, 3, 1, 'views/rbac/users/index', 1690026937, NULL, NULL, 'user/list', '用户列表', 14, NULL);
INSERT INTO `rbac_menu` VALUES (44, 'rbac.role.list', 'icon-park-twotone:permissions', NULL, 0, 1, 1, 0, 0, 0, 0, 1, 'views/rbac/roles/index', 1690026937, NULL, NULL, 'role/list', '角色列表', 14, NULL);
INSERT INTO `rbac_menu` VALUES (45, 'rbac.menus.list', 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 2, 1, 'views/rbac/menus/index', 1690026937, NULL, NULL, 'menu/list', '菜单列表', 14, NULL);
INSERT INTO `rbac_menu` VALUES (46, 'rbac.permission.list', 'mdi:user-access-control', NULL, 0, 1, 1, 0, 0, 0, 3, 1, 'views/rbac/permissions/index', 1690026937, NULL, NULL, 'permission/list', '权限列表', 14, NULL);
INSERT INTO `rbac_menu` VALUES (47, 'openstack.flavor.list', 'tabler:cpu', NULL, 0, 1, 1, 0, 0, 0, 2, 1, 'views/openstack/flavor/index', 1690026937, NULL, NULL, 'flavor/list', '配置列表', 27, NULL);
INSERT INTO `rbac_menu` VALUES (48, 'openstack.image.list', 'ep:help-filled', NULL, 0, 1, 1, 0, 0, 0, 3, 1, 'views/openstack/images/index', 1690026937, NULL, NULL, 'image/list', '镜像列表', 27, NULL);
INSERT INTO `rbac_menu` VALUES (49, 'openstack.network.list', 'mdi:wide-area-network', NULL, 0, 1, 1, 0, 0, 0, 4, 1, 'views/openstack/net/index', 1690026937, NULL, NULL, 'network/list', '网络列表', 27, NULL);
INSERT INTO `rbac_menu` VALUES (50, 'openstack.volume.list', 'ep:message-box', NULL, 0, 1, 1, 0, 0, 0, 5, 1, 'views/openstack/volumes/index', 1690026937, NULL, NULL, 'volumes/index', '卷列表', 27, NULL);
INSERT INTO `rbac_menu` VALUES (52, 'InstanceCreate', 'ep:plus', NULL, 0, 1, 1, 0, 1, 0, 0, 1, 'views/openstack/instances/Create', 1690133905, NULL, NULL, 'instance-create', '云主机新增', 27, NULL);
INSERT INTO `rbac_menu` VALUES (55, NULL, 'ep:list', NULL, 0, 1, 1, 0, 1, 0, 1, 2, '', 1690783260, NULL, NULL, NULL, '添加', 44, NULL);
INSERT INTO `rbac_menu` VALUES (56, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1690801122, NULL, NULL, NULL, '删除', 44, NULL);
INSERT INTO `rbac_menu` VALUES (57, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1690801122, NULL, NULL, NULL, '修改', 44, NULL);
INSERT INTO `rbac_menu` VALUES (58, NULL, NULL, NULL, 0, 1, 1, 0, 0, 0, 0, 2, '', 1691726747, NULL, NULL, NULL, '查看', 44, NULL);
INSERT INTO `rbac_menu` VALUES (59, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691726747, NULL, NULL, NULL, '查看', 45, NULL);
INSERT INTO `rbac_menu` VALUES (60, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691726747, NULL, NULL, NULL, '添加', 45, NULL);
INSERT INTO `rbac_menu` VALUES (61, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691726747, NULL, NULL, NULL, '删除', 45, NULL);
INSERT INTO `rbac_menu` VALUES (62, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691726747, NULL, NULL, NULL, '修改', 45, NULL);
INSERT INTO `rbac_menu` VALUES (63, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691726747, NULL, NULL, NULL, '查看', 43, NULL);
INSERT INTO `rbac_menu` VALUES (64, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691726747, NULL, NULL, NULL, '添加', 43, NULL);
INSERT INTO `rbac_menu` VALUES (65, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691726747, NULL, NULL, NULL, '删除', 43, NULL);
INSERT INTO `rbac_menu` VALUES (66, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 0, 2, '', 1691726747, NULL, NULL, NULL, '修改', 43, NULL);
INSERT INTO `rbac_menu` VALUES (67, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691726747, NULL, NULL, NULL, '查看', 46, NULL);
INSERT INTO `rbac_menu` VALUES (68, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 0, 2, '', 1691726747, NULL, NULL, NULL, '添加', 46, NULL);
INSERT INTO `rbac_menu` VALUES (69, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691726747, NULL, NULL, NULL, '删除', 46, NULL);
INSERT INTO `rbac_menu` VALUES (70, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691726747, NULL, NULL, NULL, '修改', 46, NULL);
INSERT INTO `rbac_menu` VALUES (71, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 42, NULL);
INSERT INTO `rbac_menu` VALUES (72, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '修改', 42, NULL);
INSERT INTO `rbac_menu` VALUES (73, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 42, NULL);
INSERT INTO `rbac_menu` VALUES (74, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '开机', 42, NULL);
INSERT INTO `rbac_menu` VALUES (75, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '关机', 42, NULL);
INSERT INTO `rbac_menu` VALUES (76, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 6, 2, '', 1691730632, NULL, NULL, NULL, '详情', 42, NULL);
INSERT INTO `rbac_menu` VALUES (77, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 7, 2, '', 1691730632, NULL, NULL, NULL, '软重启', 42, NULL);
INSERT INTO `rbac_menu` VALUES (78, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 8, 2, '', 1691730632, NULL, NULL, NULL, '硬重启', 42, NULL);
INSERT INTO `rbac_menu` VALUES (79, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 9, 2, '', 1691730632, NULL, NULL, NULL, '控制台', 42, NULL);
INSERT INTO `rbac_menu` VALUES (80, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 11, 2, '', 1691730632, NULL, NULL, NULL, '调整大小', 42, NULL);
INSERT INTO `rbac_menu` VALUES (81, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 12, 2, '', 1691730632, NULL, NULL, NULL, '重置系统', 42, NULL);
INSERT INTO `rbac_menu` VALUES (82, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 13, 2, '', 1691730632, NULL, NULL, NULL, '创建快照', 42, NULL);
INSERT INTO `rbac_menu` VALUES (83, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 48, NULL);
INSERT INTO `rbac_menu` VALUES (84, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 48, NULL);
INSERT INTO `rbac_menu` VALUES (85, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 48, NULL);
INSERT INTO `rbac_menu` VALUES (86, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 48, NULL);
INSERT INTO `rbac_menu` VALUES (87, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '详情', 48, NULL);
INSERT INTO `rbac_menu` VALUES (88, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 49, NULL);
INSERT INTO `rbac_menu` VALUES (89, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 49, NULL);
INSERT INTO `rbac_menu` VALUES (90, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 49, NULL);
INSERT INTO `rbac_menu` VALUES (91, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 49, NULL);
INSERT INTO `rbac_menu` VALUES (92, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '详情', 49, NULL);
INSERT INTO `rbac_menu` VALUES (93, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 50, NULL);
INSERT INTO `rbac_menu` VALUES (94, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 50, NULL);
INSERT INTO `rbac_menu` VALUES (95, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 50, NULL);
INSERT INTO `rbac_menu` VALUES (96, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 50, NULL);
INSERT INTO `rbac_menu` VALUES (97, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 6, 2, '', 1691730632, NULL, NULL, NULL, '详情', 50, NULL);
INSERT INTO `rbac_menu` VALUES (98, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 7, 2, '', 1691730632, NULL, NULL, NULL, '挂载', 50, NULL);
INSERT INTO `rbac_menu` VALUES (99, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 8, 2, '', 1691730632, NULL, NULL, NULL, '分离', 50, NULL);
INSERT INTO `rbac_menu` VALUES (100, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 9, 2, '', 1691730632, NULL, NULL, NULL, '扩容', 50, NULL);
INSERT INTO `rbac_menu` VALUES (101, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 10, 2, '', 1691730632, NULL, NULL, NULL, '创建快照', 50, NULL);
INSERT INTO `rbac_menu` VALUES (104, NULL, NULL, NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 42, NULL);
INSERT INTO `rbac_menu` VALUES (105, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 30, NULL);
INSERT INTO `rbac_menu` VALUES (106, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 30, NULL);
INSERT INTO `rbac_menu` VALUES (107, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 30, NULL);
INSERT INTO `rbac_menu` VALUES (108, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 30, NULL);
INSERT INTO `rbac_menu` VALUES (109, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 6, 2, '', 1691730632, NULL, NULL, NULL, '详情', 30, NULL);
INSERT INTO `rbac_menu` VALUES (110, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 47, NULL);
INSERT INTO `rbac_menu` VALUES (111, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 47, NULL);
INSERT INTO `rbac_menu` VALUES (112, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 47, NULL);
INSERT INTO `rbac_menu` VALUES (113, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 0, 2, '', 1691730632, NULL, NULL, NULL, '修改', 47, NULL);
INSERT INTO `rbac_menu` VALUES (114, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '详情', 47, NULL);
INSERT INTO `rbac_menu` VALUES (115, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 37, NULL);
INSERT INTO `rbac_menu` VALUES (116, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 37, NULL);
INSERT INTO `rbac_menu` VALUES (117, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 37, NULL);
INSERT INTO `rbac_menu` VALUES (118, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 37, NULL);
INSERT INTO `rbac_menu` VALUES (119, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 0, 2, '', 1691730632, NULL, NULL, NULL, '查看', 38, NULL);
INSERT INTO `rbac_menu` VALUES (120, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 38, NULL);
INSERT INTO `rbac_menu` VALUES (121, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 38, NULL);
INSERT INTO `rbac_menu` VALUES (122, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 38, NULL);
INSERT INTO `rbac_menu` VALUES (123, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '详情', 38, NULL);
INSERT INTO `rbac_menu` VALUES (124, NULL, 'ep:notification', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 26, NULL);
INSERT INTO `rbac_menu` VALUES (125, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 32, NULL);
INSERT INTO `rbac_menu` VALUES (126, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 1, 2, '', 1691730632, NULL, NULL, NULL, '查看', 39, NULL);
INSERT INTO `rbac_menu` VALUES (127, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 2, 2, '', 1691730632, NULL, NULL, NULL, '添加', 39, NULL);
INSERT INTO `rbac_menu` VALUES (128, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 3, 2, '', 1691730632, NULL, NULL, NULL, '删除', 39, NULL);
INSERT INTO `rbac_menu` VALUES (129, NULL, 'ep:minus', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1691730632, NULL, NULL, NULL, '修改', 39, NULL);
INSERT INTO `rbac_menu` VALUES (130, NULL, 'ep:menu', NULL, 0, 1, 1, 0, 0, 0, 5, 2, '', 1691730632, NULL, NULL, NULL, '详情', 39, NULL);
INSERT INTO `rbac_menu` VALUES (133, NULL, 'ep:plus', NULL, 0, 1, 1, 0, 0, 0, 4, 2, '', 1699076514, NULL, NULL, NULL, '分配权限', 43, NULL);

-- ----------------------------
-- Table structure for rbac_menus_permissions
-- ----------------------------
DROP TABLE IF EXISTS `rbac_menus_permissions`;
CREATE TABLE `rbac_menus_permissions`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `menus_id` int(11) NULL DEFAULT NULL COMMENT '菜单ID',
  `permission_id` int(11) NULL DEFAULT NULL COMMENT '权限ID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `menus_id`(`menus_id`) USING BTREE,
  INDEX `permission_id`(`permission_id`) USING BTREE,
  INDEX `ix_rbac_menus_permissions_id`(`id`) USING BTREE,
  CONSTRAINT `rbac_menus_permissions_ibfk_1` FOREIGN KEY (`menus_id`) REFERENCES `rbac_menu` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `rbac_menus_permissions_ibfk_2` FOREIGN KEY (`permission_id`) REFERENCES `rbac_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 98 CHARACTER SET = utf8 COLLATE = utf8_bin ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_menus_permissions
-- ----------------------------
INSERT INTO `rbac_menus_permissions` VALUES (3, 41, 8);
INSERT INTO `rbac_menus_permissions` VALUES (4, 41, 9);
INSERT INTO `rbac_menus_permissions` VALUES (5, 44, 42);
INSERT INTO `rbac_menus_permissions` VALUES (6, 55, 57);
INSERT INTO `rbac_menus_permissions` VALUES (7, 56, 58);
INSERT INTO `rbac_menus_permissions` VALUES (8, 57, 59);
INSERT INTO `rbac_menus_permissions` VALUES (12, 61, 49);
INSERT INTO `rbac_menus_permissions` VALUES (13, 62, 50);
INSERT INTO `rbac_menus_permissions` VALUES (14, 59, 45);
INSERT INTO `rbac_menus_permissions` VALUES (15, 60, 48);
INSERT INTO `rbac_menus_permissions` VALUES (16, 58, 43);
INSERT INTO `rbac_menus_permissions` VALUES (17, 63, 42);
INSERT INTO `rbac_menus_permissions` VALUES (18, 64, 57);
INSERT INTO `rbac_menus_permissions` VALUES (19, 65, 58);
INSERT INTO `rbac_menus_permissions` VALUES (20, 66, 59);
INSERT INTO `rbac_menus_permissions` VALUES (21, 67, 44);
INSERT INTO `rbac_menus_permissions` VALUES (22, 68, 51);
INSERT INTO `rbac_menus_permissions` VALUES (23, 70, 53);
INSERT INTO `rbac_menus_permissions` VALUES (24, 52, 9);
INSERT INTO `rbac_menus_permissions` VALUES (25, 52, 38);
INSERT INTO `rbac_menus_permissions` VALUES (26, 71, 38);
INSERT INTO `rbac_menus_permissions` VALUES (27, 72, 16);
INSERT INTO `rbac_menus_permissions` VALUES (28, 73, 127);
INSERT INTO `rbac_menus_permissions` VALUES (29, 74, 19);
INSERT INTO `rbac_menus_permissions` VALUES (30, 75, 18);
INSERT INTO `rbac_menus_permissions` VALUES (31, 76, 17);
INSERT INTO `rbac_menus_permissions` VALUES (32, 77, 21);
INSERT INTO `rbac_menus_permissions` VALUES (33, 78, 21);
INSERT INTO `rbac_menus_permissions` VALUES (34, 79, 22);
INSERT INTO `rbac_menus_permissions` VALUES (35, 80, 88);
INSERT INTO `rbac_menus_permissions` VALUES (36, 81, 89);
INSERT INTO `rbac_menus_permissions` VALUES (37, 82, 87);
INSERT INTO `rbac_menus_permissions` VALUES (38, 83, 24);
INSERT INTO `rbac_menus_permissions` VALUES (39, 83, 39);
INSERT INTO `rbac_menus_permissions` VALUES (40, 84, 25);
INSERT INTO `rbac_menus_permissions` VALUES (41, 85, 26);
INSERT INTO `rbac_menus_permissions` VALUES (42, 86, 27);
INSERT INTO `rbac_menus_permissions` VALUES (43, 87, 28);
INSERT INTO `rbac_menus_permissions` VALUES (44, 88, 92);
INSERT INTO `rbac_menus_permissions` VALUES (45, 89, 93);
INSERT INTO `rbac_menus_permissions` VALUES (46, 90, 95);
INSERT INTO `rbac_menus_permissions` VALUES (47, 91, 94);
INSERT INTO `rbac_menus_permissions` VALUES (48, 92, 96);
INSERT INTO `rbac_menus_permissions` VALUES (49, 93, 41);
INSERT INTO `rbac_menus_permissions` VALUES (50, 94, 60);
INSERT INTO `rbac_menus_permissions` VALUES (51, 95, 61);
INSERT INTO `rbac_menus_permissions` VALUES (52, 96, 62);
INSERT INTO `rbac_menus_permissions` VALUES (53, 97, 63);
INSERT INTO `rbac_menus_permissions` VALUES (54, 98, 111);
INSERT INTO `rbac_menus_permissions` VALUES (55, 99, 112);
INSERT INTO `rbac_menus_permissions` VALUES (56, 100, 113);
INSERT INTO `rbac_menus_permissions` VALUES (57, 101, 114);
INSERT INTO `rbac_menus_permissions` VALUES (60, 104, 69);
INSERT INTO `rbac_menus_permissions` VALUES (61, 105, 46);
INSERT INTO `rbac_menus_permissions` VALUES (62, 106, 68);
INSERT INTO `rbac_menus_permissions` VALUES (63, 107, 69);
INSERT INTO `rbac_menus_permissions` VALUES (64, 108, 70);
INSERT INTO `rbac_menus_permissions` VALUES (65, 109, 71);
INSERT INTO `rbac_menus_permissions` VALUES (66, 110, 130);
INSERT INTO `rbac_menus_permissions` VALUES (67, 111, 131);
INSERT INTO `rbac_menus_permissions` VALUES (68, 112, 132);
INSERT INTO `rbac_menus_permissions` VALUES (69, 113, 133);
INSERT INTO `rbac_menus_permissions` VALUES (70, 114, 134);
INSERT INTO `rbac_menus_permissions` VALUES (71, 115, 82);
INSERT INTO `rbac_menus_permissions` VALUES (72, 116, 78);
INSERT INTO `rbac_menus_permissions` VALUES (73, 117, 79);
INSERT INTO `rbac_menus_permissions` VALUES (74, 118, 80);
INSERT INTO `rbac_menus_permissions` VALUES (75, 119, 82);
INSERT INTO `rbac_menus_permissions` VALUES (76, 120, 83);
INSERT INTO `rbac_menus_permissions` VALUES (77, 121, 84);
INSERT INTO `rbac_menus_permissions` VALUES (78, 122, 85);
INSERT INTO `rbac_menus_permissions` VALUES (79, 123, 86);
INSERT INTO `rbac_menus_permissions` VALUES (80, 124, 73);
INSERT INTO `rbac_menus_permissions` VALUES (81, 124, 74);
INSERT INTO `rbac_menus_permissions` VALUES (82, 125, 47);
INSERT INTO `rbac_menus_permissions` VALUES (83, 126, 137);
INSERT INTO `rbac_menus_permissions` VALUES (84, 127, 138);
INSERT INTO `rbac_menus_permissions` VALUES (85, 128, 139);
INSERT INTO `rbac_menus_permissions` VALUES (86, 129, 140);
INSERT INTO `rbac_menus_permissions` VALUES (87, 130, 141);
INSERT INTO `rbac_menus_permissions` VALUES (88, 52, 39);
INSERT INTO `rbac_menus_permissions` VALUES (89, 52, 92);
INSERT INTO `rbac_menus_permissions` VALUES (90, 52, 122);
INSERT INTO `rbac_menus_permissions` VALUES (91, 52, 130);
INSERT INTO `rbac_menus_permissions` VALUES (92, 52, 137);
INSERT INTO `rbac_menus_permissions` VALUES (95, 133, 123);
INSERT INTO `rbac_menus_permissions` VALUES (96, 133, 122);
INSERT INTO `rbac_menus_permissions` VALUES (97, 133, 125);

-- ----------------------------
-- Table structure for rbac_permission
-- ----------------------------
DROP TABLE IF EXISTS `rbac_permission`;
CREATE TABLE `rbac_permission`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '权限名',
  `method` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '方法',
  `api_url` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'api_url地址',
  `web_url` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'web_url地址',
  `identification` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '权限标识',
  `visible` int(11) NULL DEFAULT NULL COMMENT '是否显示',
  `menu_id` int(11) NULL DEFAULT NULL COMMENT '菜单ID',
  `sort` int(11) NULL DEFAULT NULL COMMENT '显示顺序',
  `status` int(11) NULL DEFAULT NULL COMMENT '状态',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `pid` int(11) NULL DEFAULT NULL COMMENT '父菜单',
  `type` int(11) NULL DEFAULT NULL COMMENT '菜单类型',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `identification`(`identification`) USING BTREE,
  INDEX `ix_rbac_permission_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 144 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_permission
-- ----------------------------
INSERT INTO `rbac_permission` VALUES (8, '云主机列表', 'POST', NULL, NULL, 'vms:instance', NULL, NULL, 0, 0, 1689673507, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (9, '添加', 'POST', NULL, NULL, 'vms:instance:add', NULL, NULL, 0, 0, 1689673507, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (16, '修改', 'POST', NULL, NULL, 'vms:instance:update', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (17, '详情', 'POST', NULL, NULL, 'vms:instance:info', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (18, '关机', 'POST', NULL, NULL, 'vms:instance:shutdown', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (19, '开机', 'POST', NULL, NULL, 'vms:instance:start', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (20, '软重启', 'POST', NULL, NULL, 'vms:instance:softreboot', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (21, '硬重启', 'POST', NULL, NULL, 'vms:instance:hardreboot', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (22, 'VNC', 'POST', NULL, NULL, 'vms:instance:vnc', NULL, NULL, 0, 0, 1689678313, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (24, '镜像列表', 'POST', NULL, NULL, 'vms:image', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (25, '新增', 'POST', NULL, NULL, 'vms:image:add', NULL, NULL, 0, 0, 1689678313, NULL, 24, 2);
INSERT INTO `rbac_permission` VALUES (26, '删除', 'POST', NULL, NULL, 'vms:image:delete', NULL, NULL, 0, 0, 1689678313, NULL, 24, 2);
INSERT INTO `rbac_permission` VALUES (27, '修改', 'POST', NULL, NULL, 'vms:image:update', NULL, NULL, 0, 0, 1689678313, NULL, 24, 2);
INSERT INTO `rbac_permission` VALUES (28, '详情', 'POST', NULL, NULL, 'vms:image:info', NULL, NULL, 0, 0, 1689678313, NULL, 24, 2);
INSERT INTO `rbac_permission` VALUES (30, '卷列表', 'POST', NULL, NULL, 'vms:volume', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (31, '用户列表', 'POST', NULL, NULL, 'rbac:user', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (32, '角色列表', 'POST', NULL, NULL, 'rbac:role', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (33, '权限列表', 'POST', NULL, NULL, 'rbac:permission', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (34, '菜单列表', 'POST', NULL, NULL, 'rbac:menu', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (35, '主机列表', 'POST', NULL, NULL, 'vms:host', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (36, '系统日志', 'POST', NULL, NULL, 'sys:log', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (38, '查看', 'POST', NULL, NULL, 'vms:instance:list', NULL, NULL, 0, 0, 1690010450, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (39, '查看', 'POST', NULL, NULL, 'vms:image:list', NULL, NULL, 0, 0, 1690010450, NULL, 24, 1);
INSERT INTO `rbac_permission` VALUES (41, '查看', 'POST', NULL, NULL, 'vms:volume:list', NULL, NULL, 0, 0, 1690010450, NULL, 30, 1);
INSERT INTO `rbac_permission` VALUES (42, '查看', 'POST', NULL, NULL, 'rbac:user:list', NULL, NULL, 0, 0, 1690010450, NULL, 31, 1);
INSERT INTO `rbac_permission` VALUES (43, '查看', 'POST', NULL, NULL, 'rbac:role:list', NULL, NULL, 0, 0, 1690010450, NULL, 32, 1);
INSERT INTO `rbac_permission` VALUES (44, '查看', 'POST', NULL, NULL, 'rbac:permission:list', NULL, NULL, 0, 0, 1690010450, NULL, 33, 1);
INSERT INTO `rbac_permission` VALUES (45, '查看', 'POST', NULL, NULL, 'rbac:menu:list', NULL, NULL, 0, 0, 1690010450, NULL, 34, 1);
INSERT INTO `rbac_permission` VALUES (46, '查看', 'POST', NULL, NULL, 'vms:host:list', NULL, NULL, 0, 0, 1690010450, NULL, 35, 1);
INSERT INTO `rbac_permission` VALUES (47, '查看', 'POST', NULL, NULL, 'sys:log:list', NULL, NULL, 0, 0, 1690010450, NULL, 36, 1);
INSERT INTO `rbac_permission` VALUES (48, '添加', 'POST', NULL, NULL, 'rbac:menu:add', NULL, NULL, 0, 0, 1690277327, NULL, 34, 2);
INSERT INTO `rbac_permission` VALUES (49, '删除', 'POST', NULL, NULL, 'rbac:menu:delete', NULL, NULL, 0, 0, 1690277327, NULL, 34, 2);
INSERT INTO `rbac_permission` VALUES (50, '修改', 'POST', NULL, NULL, 'rbac:menu:update', NULL, NULL, 0, 0, 1690277327, NULL, 34, 2);
INSERT INTO `rbac_permission` VALUES (51, '添加', 'POST', NULL, NULL, 'rbac:permission:add', NULL, NULL, 0, 0, 1690277327, NULL, 33, 2);
INSERT INTO `rbac_permission` VALUES (52, '删除', 'POST', NULL, NULL, 'rbac:permission:delete', NULL, NULL, 0, 0, 1690277327, NULL, 33, 2);
INSERT INTO `rbac_permission` VALUES (53, '修改', 'POST', NULL, NULL, 'rbac:permission:update', NULL, NULL, 0, 0, 1690277327, NULL, 33, 2);
INSERT INTO `rbac_permission` VALUES (54, '添加', 'POST', NULL, NULL, 'rbac:role:add', NULL, NULL, 0, 0, 1690277327, NULL, 32, 2);
INSERT INTO `rbac_permission` VALUES (55, '删除', 'POST', NULL, NULL, 'rbac:role:delete', NULL, NULL, 0, 0, 1690277327, NULL, 32, 2);
INSERT INTO `rbac_permission` VALUES (56, '修改', 'POST', NULL, NULL, 'rbac:role:update', NULL, NULL, 0, 0, 1690277327, NULL, 32, 2);
INSERT INTO `rbac_permission` VALUES (57, '添加', 'POST', NULL, NULL, 'rbac:user:add', NULL, NULL, 0, 0, 1690277327, NULL, 31, 2);
INSERT INTO `rbac_permission` VALUES (58, '删除', 'POST', NULL, NULL, 'rbac:user:delete', NULL, NULL, 0, 0, 1690277327, NULL, 31, 2);
INSERT INTO `rbac_permission` VALUES (59, '修改', 'POST', NULL, NULL, 'rbac:user:update', NULL, NULL, 0, 0, 1690277327, NULL, 31, 2);
INSERT INTO `rbac_permission` VALUES (60, '添加', 'POST', NULL, NULL, 'vms:volume:add', NULL, NULL, 0, 0, 1690277327, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (61, '删除', 'POST', NULL, NULL, 'vms:volume:delete', NULL, NULL, 0, 0, 1690277327, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (62, '修改', 'POST', NULL, NULL, 'vms:volume:update', NULL, NULL, 0, 0, 1690277327, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (63, '详情', 'POST', NULL, NULL, 'vms:volume:info', NULL, NULL, 0, 0, 1690277327, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (64, '详情', 'POST', NULL, NULL, 'rbac:user:info', NULL, NULL, 0, 0, 1690277327, NULL, 31, 2);
INSERT INTO `rbac_permission` VALUES (65, '详情', 'POST', NULL, NULL, 'rbac:role:info', NULL, NULL, 0, 0, 1690277327, NULL, 32, 2);
INSERT INTO `rbac_permission` VALUES (66, '详情', 'POST', NULL, NULL, 'rbac:permission:info', NULL, NULL, 0, 0, 1690277327, NULL, 33, 2);
INSERT INTO `rbac_permission` VALUES (67, '详情', 'POST', NULL, NULL, 'rbac:menu:info', NULL, NULL, 0, 0, 1690277327, NULL, 34, 2);
INSERT INTO `rbac_permission` VALUES (68, '添加', 'POST', NULL, NULL, 'vms:host:add', NULL, NULL, 0, 0, 1690277327, NULL, 35, 2);
INSERT INTO `rbac_permission` VALUES (69, '删除', 'POST', NULL, NULL, 'vms:host:delete', NULL, NULL, 0, 0, 1690277327, NULL, 35, 2);
INSERT INTO `rbac_permission` VALUES (70, '修改', 'POST', NULL, NULL, 'vms:host:update', NULL, NULL, 0, 0, 1690277327, NULL, 35, 2);
INSERT INTO `rbac_permission` VALUES (71, '详情', 'POST', NULL, NULL, 'vms:host:info', NULL, NULL, 0, 0, 1690277327, NULL, 35, 2);
INSERT INTO `rbac_permission` VALUES (73, '系统配置', 'POST', NULL, NULL, 'sys:set', NULL, NULL, 0, 0, 1690277327, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (74, '查看', 'POST', NULL, NULL, 'sys:set:list', NULL, NULL, 0, 0, 1690277327, NULL, 73, 2);
INSERT INTO `rbac_permission` VALUES (75, '网络策略', 'POST', NULL, NULL, 'network:rule', NULL, NULL, 0, 0, 1690277327, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (76, '网络转发', 'POST', NULL, NULL, 'network:nat', NULL, NULL, 0, 0, 1690277327, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (77, '查看', 'POST', NULL, NULL, 'network:rule:list', NULL, NULL, 0, 0, 1690277327, NULL, 75, 1);
INSERT INTO `rbac_permission` VALUES (78, '添加', 'POST', NULL, NULL, 'network:rule:add', NULL, NULL, 0, 0, 1690277327, NULL, 75, 2);
INSERT INTO `rbac_permission` VALUES (79, '删除', 'POST', NULL, NULL, 'network:rule:delete', NULL, NULL, 0, 0, 1690277327, NULL, 75, 2);
INSERT INTO `rbac_permission` VALUES (80, '更新', 'POST', NULL, NULL, 'network:rule:update', NULL, NULL, 0, 0, 1690277327, NULL, 75, 2);
INSERT INTO `rbac_permission` VALUES (81, '详情', 'POST', NULL, NULL, 'network:rule:info', NULL, NULL, 0, 0, 1690277327, NULL, 75, 2);
INSERT INTO `rbac_permission` VALUES (82, '查看', 'POST', NULL, NULL, 'network:nat:list', NULL, NULL, 0, 0, 1690277327, NULL, 76, 1);
INSERT INTO `rbac_permission` VALUES (83, '添加', 'POST', NULL, NULL, 'network:nat:add', NULL, NULL, 0, 0, 1690277327, NULL, 76, 2);
INSERT INTO `rbac_permission` VALUES (84, '删除', 'POST', NULL, NULL, 'network:nat:delete', NULL, NULL, 0, 0, 1690277327, NULL, 76, 2);
INSERT INTO `rbac_permission` VALUES (85, '更新', 'POST', NULL, NULL, 'network:nat:update', NULL, NULL, 0, 0, 1690277327, NULL, 76, 2);
INSERT INTO `rbac_permission` VALUES (86, '详情', 'POST', NULL, NULL, 'network:nat:info', NULL, NULL, 0, 0, 1690277327, NULL, 76, 2);
INSERT INTO `rbac_permission` VALUES (87, '创建快照', 'POST', NULL, NULL, 'vms:instance:snapshot_image', NULL, NULL, 0, 0, 1691572412, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (88, '调整配置大小', 'POST', NULL, NULL, 'vms:instance:resize', NULL, NULL, 0, 0, 1691572412, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (89, '重置系统', 'POST', NULL, NULL, 'vms:instance:rebuild', NULL, NULL, 0, 0, 1691572412, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (91, '网络列表', 'POST', NULL, NULL, 'vms:network', NULL, NULL, 0, 0, 1691573020, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (92, '查看', 'POST', NULL, NULL, 'vms:net:list', NULL, NULL, 0, 0, 1691573020, NULL, 91, 2);
INSERT INTO `rbac_permission` VALUES (93, '添加', 'POST', NULL, NULL, 'vms:net:add', NULL, NULL, 0, 0, 1691573020, NULL, 91, 2);
INSERT INTO `rbac_permission` VALUES (94, '修改', 'POST', NULL, NULL, 'vms:net:update', NULL, NULL, 0, 0, 1691573020, NULL, 91, 2);
INSERT INTO `rbac_permission` VALUES (95, '删除', 'POST', NULL, NULL, 'vms:net:delete', NULL, NULL, 0, 0, 1691573020, NULL, 91, 2);
INSERT INTO `rbac_permission` VALUES (96, '详情', 'POST', NULL, NULL, 'vms:net:info', NULL, NULL, 0, 0, 1691573020, NULL, 91, 2);
INSERT INTO `rbac_permission` VALUES (97, '子网列表', 'POST', NULL, NULL, 'vms:subnet', NULL, NULL, 0, 0, 1691573020, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (98, '查看', 'POST', NULL, NULL, 'vms:subnet:list', NULL, NULL, 0, 0, 1691573020, NULL, 97, 2);
INSERT INTO `rbac_permission` VALUES (99, '添加', 'POST', NULL, NULL, 'vms:subnet:add', NULL, NULL, 0, 0, 1691573020, NULL, 97, 2);
INSERT INTO `rbac_permission` VALUES (100, '修改', 'POST', NULL, NULL, 'vms:subnet:update', NULL, NULL, 0, 0, 1691573020, NULL, 97, 2);
INSERT INTO `rbac_permission` VALUES (101, '删除', 'POST', NULL, NULL, 'vms:subnet:delete', NULL, NULL, 0, 0, 1691573020, NULL, 97, 2);
INSERT INTO `rbac_permission` VALUES (102, '详情', 'POST', NULL, NULL, 'vms:subnet:info', NULL, NULL, 0, 0, 1691573020, NULL, 97, 2);
INSERT INTO `rbac_permission` VALUES (103, '网络端口列表', 'POST', NULL, NULL, 'vms:netport', NULL, NULL, 0, 0, 1691573020, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (104, '查看', 'POST', NULL, NULL, 'vms:netport:list', NULL, NULL, 0, 0, 1691573020, NULL, 103, 1);
INSERT INTO `rbac_permission` VALUES (105, '添加', 'POST', NULL, NULL, 'vms:netport:add', NULL, NULL, 0, 0, 1691573020, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (106, '删除', 'POST', NULL, NULL, 'vms:netport:delete', NULL, NULL, 0, 0, 1691573020, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (107, '修改', 'POST', NULL, NULL, 'vms:netport:update', NULL, NULL, 0, 0, 1691573020, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (108, '详情', 'POST', NULL, NULL, 'vms:netport:info', NULL, NULL, 0, 0, 1691573020, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (109, '挂载', 'POST', NULL, NULL, 'vms:netport:attach', NULL, NULL, 0, 0, 1691573876, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (110, '卸载', 'POST', NULL, NULL, 'vms:netport:detach', NULL, NULL, 0, 0, 1691573876, NULL, 103, 2);
INSERT INTO `rbac_permission` VALUES (111, '挂载', 'POST', NULL, NULL, 'vms:volume:attach', NULL, NULL, 0, 0, 1691574007, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (112, '分离', 'POST', NULL, NULL, 'vms:volume:detach', NULL, NULL, 0, 0, 1691574031, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (113, '扩容', 'POST', NULL, NULL, 'vms:volume:resize', NULL, NULL, 0, 0, 1691574062, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (114, '创建快照', 'POST', NULL, NULL, 'vms:volume:addsnapshot', NULL, NULL, 0, 0, 1691574121, NULL, 30, 2);
INSERT INTO `rbac_permission` VALUES (115, '安全组', 'POST', NULL, NULL, 'vms:group', NULL, NULL, 0, 0, 1691574121, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (116, '查看', 'POST', NULL, NULL, 'vms:group:list', NULL, NULL, 0, 0, 1691574121, NULL, 115, 1);
INSERT INTO `rbac_permission` VALUES (117, '添加', 'POST', NULL, NULL, 'vms:group:add', NULL, NULL, 0, 0, 1691574121, NULL, 115, 2);
INSERT INTO `rbac_permission` VALUES (118, '删除', 'POST', NULL, NULL, 'vms:group:delete', NULL, NULL, 0, 0, 1691574121, NULL, 115, 2);
INSERT INTO `rbac_permission` VALUES (119, '更新', 'POST', NULL, NULL, 'vms:group:update', NULL, NULL, 0, 0, 1691574121, NULL, 115, 2);
INSERT INTO `rbac_permission` VALUES (120, '详情', 'POST', NULL, NULL, 'vms:group:info', NULL, NULL, 0, 0, 1691574121, NULL, 115, 2);
INSERT INTO `rbac_permission` VALUES (121, '资源配额列表', 'POST', NULL, NULL, 'vms:resource', NULL, NULL, 0, 0, 1691575893, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (122, '查看', 'POST', NULL, NULL, 'vms:resource:list', NULL, NULL, 0, 0, 1691575893, NULL, 121, 1);
INSERT INTO `rbac_permission` VALUES (123, '添加', 'POST', NULL, NULL, 'vms:resource:add', NULL, NULL, 0, 0, 1691575893, NULL, 121, 2);
INSERT INTO `rbac_permission` VALUES (124, '删除', 'POST', NULL, NULL, 'vms:resource:delete', NULL, NULL, 0, 0, 1691575893, NULL, 121, 2);
INSERT INTO `rbac_permission` VALUES (125, '修改', 'POST', NULL, NULL, 'vms:resource:update', NULL, NULL, 0, 0, 1691575893, NULL, 121, 2);
INSERT INTO `rbac_permission` VALUES (126, '详情', 'POST', NULL, NULL, 'vms:resource:info', NULL, NULL, 0, 0, 1691575893, NULL, 121, 2);
INSERT INTO `rbac_permission` VALUES (127, '删除', 'POST', NULL, NULL, 'vms:instance:delete', NULL, NULL, 0, 0, 1691730632, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (128, '配置列表', 'POST', NULL, NULL, 'vms:flavor', NULL, NULL, 0, 0, 1691730632, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (130, '查看', 'POST', NULL, NULL, 'vms:flavor:list', NULL, NULL, 0, 0, 1691730632, NULL, 128, 2);
INSERT INTO `rbac_permission` VALUES (131, '添加', 'POST', NULL, NULL, 'vms:flavor:add', NULL, NULL, 0, 0, 1691730632, NULL, 128, 2);
INSERT INTO `rbac_permission` VALUES (132, '删除', 'POST', NULL, NULL, 'vms:flavor:delete', NULL, NULL, 0, 0, 1691730632, NULL, 128, 2);
INSERT INTO `rbac_permission` VALUES (133, '修改', 'POST', NULL, NULL, 'vms:flavor:update', NULL, NULL, 0, 0, 1691730632, NULL, 128, 2);
INSERT INTO `rbac_permission` VALUES (134, '详情', 'POST', NULL, NULL, 'vms:flavor:info', NULL, NULL, 0, 0, 1691730632, NULL, 128, 2);
INSERT INTO `rbac_permission` VALUES (135, '集群列表', 'POST', NULL, NULL, 'vms:cloud', NULL, NULL, 0, 0, 1691730632, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (137, '查看', 'POST', NULL, NULL, 'vms:cloud:list', NULL, NULL, 0, 0, 1691730632, NULL, 135, 2);
INSERT INTO `rbac_permission` VALUES (138, '添加', 'POST', NULL, NULL, 'vms:cloud:add', NULL, NULL, 0, 0, 1691730632, NULL, 135, 2);
INSERT INTO `rbac_permission` VALUES (139, '删除', 'POST', NULL, NULL, 'vms:cloud:delete', NULL, NULL, 0, 0, 1691730632, NULL, 135, 2);
INSERT INTO `rbac_permission` VALUES (140, '修改', 'POST', NULL, NULL, 'vms:cloud:update', NULL, NULL, 0, 0, 1691730632, NULL, 135, 2);
INSERT INTO `rbac_permission` VALUES (141, '详情', 'POST', NULL, NULL, 'vms:cloud:info', NULL, NULL, 0, 0, 1691730632, NULL, 135, 2);

-- ----------------------------
-- Table structure for rbac_roles
-- ----------------------------
DROP TABLE IF EXISTS `rbac_roles`;
CREATE TABLE `rbac_roles`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '角色名',
  `role_key` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '角色key',
  `status` int(11) NULL DEFAULT NULL COMMENT '状态',
  `sort` int(11) NULL DEFAULT NULL COMMENT '显示顺序',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_rbac_roles_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_roles
-- ----------------------------
INSERT INTO `rbac_roles` VALUES (1, '管理员', 'string', 0, 0, 0, 'string');

-- ----------------------------
-- Table structure for rbac_roles_menus
-- ----------------------------
DROP TABLE IF EXISTS `rbac_roles_menus`;
CREATE TABLE `rbac_roles_menus`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `menu_id` int(11) NULL DEFAULT NULL COMMENT '菜单ID',
  `role_id` int(11) NULL DEFAULT NULL COMMENT '角色ID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_rbac_roles_menus_id`(`id`) USING BTREE,
  INDEX `menu_id`(`menu_id`) USING BTREE,
  INDEX `role_id`(`role_id`) USING BTREE,
  CONSTRAINT `rbac_roles_menus_ibfk_1` FOREIGN KEY (`menu_id`) REFERENCES `rbac_menu` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `rbac_roles_menus_ibfk_2` FOREIGN KEY (`role_id`) REFERENCES `rbac_roles` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 386 CHARACTER SET = utf8 COLLATE = utf8_bin ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_roles_menus
-- ----------------------------
INSERT INTO `rbac_roles_menus` VALUES (1, 11, 1);
INSERT INTO `rbac_roles_menus` VALUES (2, 20, 1);
INSERT INTO `rbac_roles_menus` VALUES (3, 21, 1);
INSERT INTO `rbac_roles_menus` VALUES (4, 22, 1);
INSERT INTO `rbac_roles_menus` VALUES (5, 23, 1);
INSERT INTO `rbac_roles_menus` VALUES (6, 24, 1);
INSERT INTO `rbac_roles_menus` VALUES (7, 26, 1);
INSERT INTO `rbac_roles_menus` VALUES (8, 30, 1);
INSERT INTO `rbac_roles_menus` VALUES (9, 32, 1);
INSERT INTO `rbac_roles_menus` VALUES (10, 37, 1);
INSERT INTO `rbac_roles_menus` VALUES (11, 38, 1);
INSERT INTO `rbac_roles_menus` VALUES (12, 39, 1);
INSERT INTO `rbac_roles_menus` VALUES (13, 41, 1);
INSERT INTO `rbac_roles_menus` VALUES (14, 42, 1);
INSERT INTO `rbac_roles_menus` VALUES (15, 43, 1);
INSERT INTO `rbac_roles_menus` VALUES (16, 45, 1);
INSERT INTO `rbac_roles_menus` VALUES (17, 46, 1);
INSERT INTO `rbac_roles_menus` VALUES (18, 47, 1);
INSERT INTO `rbac_roles_menus` VALUES (19, 48, 1);
INSERT INTO `rbac_roles_menus` VALUES (20, 49, 1);
INSERT INTO `rbac_roles_menus` VALUES (21, 50, 1);
INSERT INTO `rbac_roles_menus` VALUES (22, 52, 1);
INSERT INTO `rbac_roles_menus` VALUES (25, 55, 1);
INSERT INTO `rbac_roles_menus` VALUES (26, 56, 1);
INSERT INTO `rbac_roles_menus` VALUES (27, 57, 1);
INSERT INTO `rbac_roles_menus` VALUES (87, 27, 3);
INSERT INTO `rbac_roles_menus` VALUES (90, 14, 1);
INSERT INTO `rbac_roles_menus` VALUES (91, 25, 1);
INSERT INTO `rbac_roles_menus` VALUES (92, 27, 1);
INSERT INTO `rbac_roles_menus` VALUES (93, 29, 1);
INSERT INTO `rbac_roles_menus` VALUES (94, 36, 1);
INSERT INTO `rbac_roles_menus` VALUES (95, 44, 1);
INSERT INTO `rbac_roles_menus` VALUES (96, 58, 1);
INSERT INTO `rbac_roles_menus` VALUES (97, 59, 1);
INSERT INTO `rbac_roles_menus` VALUES (98, 60, 1);
INSERT INTO `rbac_roles_menus` VALUES (99, 61, 1);
INSERT INTO `rbac_roles_menus` VALUES (100, 62, 1);
INSERT INTO `rbac_roles_menus` VALUES (101, 63, 1);
INSERT INTO `rbac_roles_menus` VALUES (102, 64, 1);
INSERT INTO `rbac_roles_menus` VALUES (103, 65, 1);
INSERT INTO `rbac_roles_menus` VALUES (104, 66, 1);
INSERT INTO `rbac_roles_menus` VALUES (105, 67, 1);
INSERT INTO `rbac_roles_menus` VALUES (106, 68, 1);
INSERT INTO `rbac_roles_menus` VALUES (107, 69, 1);
INSERT INTO `rbac_roles_menus` VALUES (108, 70, 1);
INSERT INTO `rbac_roles_menus` VALUES (109, 71, 1);
INSERT INTO `rbac_roles_menus` VALUES (110, 72, 1);
INSERT INTO `rbac_roles_menus` VALUES (111, 73, 1);
INSERT INTO `rbac_roles_menus` VALUES (112, 74, 1);
INSERT INTO `rbac_roles_menus` VALUES (113, 75, 1);
INSERT INTO `rbac_roles_menus` VALUES (114, 76, 1);
INSERT INTO `rbac_roles_menus` VALUES (115, 77, 1);
INSERT INTO `rbac_roles_menus` VALUES (116, 78, 1);
INSERT INTO `rbac_roles_menus` VALUES (117, 79, 1);
INSERT INTO `rbac_roles_menus` VALUES (118, 80, 1);
INSERT INTO `rbac_roles_menus` VALUES (119, 81, 1);
INSERT INTO `rbac_roles_menus` VALUES (120, 82, 1);
INSERT INTO `rbac_roles_menus` VALUES (121, 83, 1);
INSERT INTO `rbac_roles_menus` VALUES (122, 84, 1);
INSERT INTO `rbac_roles_menus` VALUES (123, 85, 1);
INSERT INTO `rbac_roles_menus` VALUES (124, 86, 1);
INSERT INTO `rbac_roles_menus` VALUES (125, 87, 1);
INSERT INTO `rbac_roles_menus` VALUES (126, 88, 1);
INSERT INTO `rbac_roles_menus` VALUES (127, 89, 1);
INSERT INTO `rbac_roles_menus` VALUES (128, 90, 1);
INSERT INTO `rbac_roles_menus` VALUES (129, 91, 1);
INSERT INTO `rbac_roles_menus` VALUES (130, 92, 1);
INSERT INTO `rbac_roles_menus` VALUES (131, 93, 1);
INSERT INTO `rbac_roles_menus` VALUES (132, 94, 1);
INSERT INTO `rbac_roles_menus` VALUES (133, 95, 1);
INSERT INTO `rbac_roles_menus` VALUES (134, 96, 1);
INSERT INTO `rbac_roles_menus` VALUES (135, 97, 1);
INSERT INTO `rbac_roles_menus` VALUES (136, 98, 1);
INSERT INTO `rbac_roles_menus` VALUES (137, 99, 1);
INSERT INTO `rbac_roles_menus` VALUES (138, 100, 1);
INSERT INTO `rbac_roles_menus` VALUES (139, 101, 1);
INSERT INTO `rbac_roles_menus` VALUES (140, 104, 1);
INSERT INTO `rbac_roles_menus` VALUES (141, 105, 1);
INSERT INTO `rbac_roles_menus` VALUES (142, 106, 1);
INSERT INTO `rbac_roles_menus` VALUES (143, 107, 1);
INSERT INTO `rbac_roles_menus` VALUES (144, 108, 1);
INSERT INTO `rbac_roles_menus` VALUES (145, 109, 1);
INSERT INTO `rbac_roles_menus` VALUES (146, 110, 1);
INSERT INTO `rbac_roles_menus` VALUES (147, 111, 1);
INSERT INTO `rbac_roles_menus` VALUES (148, 112, 1);
INSERT INTO `rbac_roles_menus` VALUES (149, 113, 1);
INSERT INTO `rbac_roles_menus` VALUES (150, 114, 1);
INSERT INTO `rbac_roles_menus` VALUES (151, 115, 1);
INSERT INTO `rbac_roles_menus` VALUES (152, 116, 1);
INSERT INTO `rbac_roles_menus` VALUES (153, 117, 1);
INSERT INTO `rbac_roles_menus` VALUES (154, 118, 1);
INSERT INTO `rbac_roles_menus` VALUES (155, 119, 1);
INSERT INTO `rbac_roles_menus` VALUES (156, 120, 1);
INSERT INTO `rbac_roles_menus` VALUES (157, 121, 1);
INSERT INTO `rbac_roles_menus` VALUES (158, 122, 1);
INSERT INTO `rbac_roles_menus` VALUES (159, 123, 1);
INSERT INTO `rbac_roles_menus` VALUES (160, 124, 1);
INSERT INTO `rbac_roles_menus` VALUES (161, 125, 1);
INSERT INTO `rbac_roles_menus` VALUES (162, 126, 1);
INSERT INTO `rbac_roles_menus` VALUES (163, 127, 1);
INSERT INTO `rbac_roles_menus` VALUES (164, 128, 1);
INSERT INTO `rbac_roles_menus` VALUES (165, 129, 1);
INSERT INTO `rbac_roles_menus` VALUES (166, 130, 1);
INSERT INTO `rbac_roles_menus` VALUES (168, 42, 3);
INSERT INTO `rbac_roles_menus` VALUES (169, 47, 3);
INSERT INTO `rbac_roles_menus` VALUES (170, 48, 3);
INSERT INTO `rbac_roles_menus` VALUES (171, 49, 3);
INSERT INTO `rbac_roles_menus` VALUES (172, 50, 3);
INSERT INTO `rbac_roles_menus` VALUES (173, 71, 3);
INSERT INTO `rbac_roles_menus` VALUES (174, 72, 3);
INSERT INTO `rbac_roles_menus` VALUES (175, 73, 3);
INSERT INTO `rbac_roles_menus` VALUES (176, 74, 3);
INSERT INTO `rbac_roles_menus` VALUES (177, 75, 3);
INSERT INTO `rbac_roles_menus` VALUES (178, 76, 3);
INSERT INTO `rbac_roles_menus` VALUES (179, 77, 3);
INSERT INTO `rbac_roles_menus` VALUES (180, 78, 3);
INSERT INTO `rbac_roles_menus` VALUES (181, 79, 3);
INSERT INTO `rbac_roles_menus` VALUES (182, 80, 3);
INSERT INTO `rbac_roles_menus` VALUES (183, 81, 3);
INSERT INTO `rbac_roles_menus` VALUES (184, 82, 3);
INSERT INTO `rbac_roles_menus` VALUES (185, 83, 3);
INSERT INTO `rbac_roles_menus` VALUES (186, 84, 3);
INSERT INTO `rbac_roles_menus` VALUES (187, 85, 3);
INSERT INTO `rbac_roles_menus` VALUES (188, 86, 3);
INSERT INTO `rbac_roles_menus` VALUES (189, 87, 3);
INSERT INTO `rbac_roles_menus` VALUES (190, 88, 3);
INSERT INTO `rbac_roles_menus` VALUES (191, 89, 3);
INSERT INTO `rbac_roles_menus` VALUES (192, 90, 3);
INSERT INTO `rbac_roles_menus` VALUES (193, 91, 3);
INSERT INTO `rbac_roles_menus` VALUES (194, 92, 3);
INSERT INTO `rbac_roles_menus` VALUES (195, 93, 3);
INSERT INTO `rbac_roles_menus` VALUES (196, 94, 3);
INSERT INTO `rbac_roles_menus` VALUES (197, 95, 3);
INSERT INTO `rbac_roles_menus` VALUES (198, 96, 3);
INSERT INTO `rbac_roles_menus` VALUES (199, 97, 3);
INSERT INTO `rbac_roles_menus` VALUES (200, 98, 3);
INSERT INTO `rbac_roles_menus` VALUES (201, 99, 3);
INSERT INTO `rbac_roles_menus` VALUES (202, 100, 3);
INSERT INTO `rbac_roles_menus` VALUES (203, 101, 3);
INSERT INTO `rbac_roles_menus` VALUES (204, 104, 3);
INSERT INTO `rbac_roles_menus` VALUES (205, 110, 3);
INSERT INTO `rbac_roles_menus` VALUES (206, 111, 3);
INSERT INTO `rbac_roles_menus` VALUES (207, 112, 3);
INSERT INTO `rbac_roles_menus` VALUES (208, 113, 3);
INSERT INTO `rbac_roles_menus` VALUES (209, 114, 3);
INSERT INTO `rbac_roles_menus` VALUES (292, 58, 2);
INSERT INTO `rbac_roles_menus` VALUES (293, 14, 2);
INSERT INTO `rbac_roles_menus` VALUES (294, 44, 2);
INSERT INTO `rbac_roles_menus` VALUES (295, 55, 2);
INSERT INTO `rbac_roles_menus` VALUES (296, 27, 2);
INSERT INTO `rbac_roles_menus` VALUES (297, 29, 2);
INSERT INTO `rbac_roles_menus` VALUES (298, 30, 2);
INSERT INTO `rbac_roles_menus` VALUES (299, 36, 2);
INSERT INTO `rbac_roles_menus` VALUES (300, 37, 2);
INSERT INTO `rbac_roles_menus` VALUES (301, 38, 2);
INSERT INTO `rbac_roles_menus` VALUES (302, 39, 2);
INSERT INTO `rbac_roles_menus` VALUES (303, 42, 2);
INSERT INTO `rbac_roles_menus` VALUES (304, 43, 2);
INSERT INTO `rbac_roles_menus` VALUES (305, 45, 2);
INSERT INTO `rbac_roles_menus` VALUES (306, 46, 2);
INSERT INTO `rbac_roles_menus` VALUES (307, 47, 2);
INSERT INTO `rbac_roles_menus` VALUES (308, 48, 2);
INSERT INTO `rbac_roles_menus` VALUES (309, 49, 2);
INSERT INTO `rbac_roles_menus` VALUES (310, 50, 2);
INSERT INTO `rbac_roles_menus` VALUES (311, 52, 2);
INSERT INTO `rbac_roles_menus` VALUES (312, 56, 2);
INSERT INTO `rbac_roles_menus` VALUES (313, 57, 2);
INSERT INTO `rbac_roles_menus` VALUES (314, 59, 2);
INSERT INTO `rbac_roles_menus` VALUES (315, 60, 2);
INSERT INTO `rbac_roles_menus` VALUES (316, 61, 2);
INSERT INTO `rbac_roles_menus` VALUES (317, 62, 2);
INSERT INTO `rbac_roles_menus` VALUES (318, 63, 2);
INSERT INTO `rbac_roles_menus` VALUES (319, 64, 2);
INSERT INTO `rbac_roles_menus` VALUES (320, 65, 2);
INSERT INTO `rbac_roles_menus` VALUES (321, 66, 2);
INSERT INTO `rbac_roles_menus` VALUES (322, 67, 2);
INSERT INTO `rbac_roles_menus` VALUES (323, 68, 2);
INSERT INTO `rbac_roles_menus` VALUES (324, 69, 2);
INSERT INTO `rbac_roles_menus` VALUES (325, 70, 2);
INSERT INTO `rbac_roles_menus` VALUES (326, 71, 2);
INSERT INTO `rbac_roles_menus` VALUES (327, 72, 2);
INSERT INTO `rbac_roles_menus` VALUES (328, 73, 2);
INSERT INTO `rbac_roles_menus` VALUES (329, 74, 2);
INSERT INTO `rbac_roles_menus` VALUES (330, 75, 2);
INSERT INTO `rbac_roles_menus` VALUES (331, 76, 2);
INSERT INTO `rbac_roles_menus` VALUES (332, 77, 2);
INSERT INTO `rbac_roles_menus` VALUES (333, 78, 2);
INSERT INTO `rbac_roles_menus` VALUES (334, 79, 2);
INSERT INTO `rbac_roles_menus` VALUES (335, 80, 2);
INSERT INTO `rbac_roles_menus` VALUES (336, 81, 2);
INSERT INTO `rbac_roles_menus` VALUES (337, 82, 2);
INSERT INTO `rbac_roles_menus` VALUES (338, 83, 2);
INSERT INTO `rbac_roles_menus` VALUES (339, 84, 2);
INSERT INTO `rbac_roles_menus` VALUES (340, 85, 2);
INSERT INTO `rbac_roles_menus` VALUES (341, 86, 2);
INSERT INTO `rbac_roles_menus` VALUES (342, 87, 2);
INSERT INTO `rbac_roles_menus` VALUES (343, 88, 2);
INSERT INTO `rbac_roles_menus` VALUES (344, 89, 2);
INSERT INTO `rbac_roles_menus` VALUES (345, 90, 2);
INSERT INTO `rbac_roles_menus` VALUES (346, 91, 2);
INSERT INTO `rbac_roles_menus` VALUES (347, 92, 2);
INSERT INTO `rbac_roles_menus` VALUES (348, 93, 2);
INSERT INTO `rbac_roles_menus` VALUES (349, 94, 2);
INSERT INTO `rbac_roles_menus` VALUES (350, 95, 2);
INSERT INTO `rbac_roles_menus` VALUES (351, 96, 2);
INSERT INTO `rbac_roles_menus` VALUES (352, 97, 2);
INSERT INTO `rbac_roles_menus` VALUES (353, 98, 2);
INSERT INTO `rbac_roles_menus` VALUES (354, 99, 2);
INSERT INTO `rbac_roles_menus` VALUES (355, 100, 2);
INSERT INTO `rbac_roles_menus` VALUES (356, 101, 2);
INSERT INTO `rbac_roles_menus` VALUES (357, 104, 2);
INSERT INTO `rbac_roles_menus` VALUES (358, 105, 2);
INSERT INTO `rbac_roles_menus` VALUES (359, 106, 2);
INSERT INTO `rbac_roles_menus` VALUES (360, 107, 2);
INSERT INTO `rbac_roles_menus` VALUES (361, 108, 2);
INSERT INTO `rbac_roles_menus` VALUES (362, 109, 2);
INSERT INTO `rbac_roles_menus` VALUES (363, 110, 2);
INSERT INTO `rbac_roles_menus` VALUES (364, 111, 2);
INSERT INTO `rbac_roles_menus` VALUES (365, 112, 2);
INSERT INTO `rbac_roles_menus` VALUES (366, 113, 2);
INSERT INTO `rbac_roles_menus` VALUES (367, 114, 2);
INSERT INTO `rbac_roles_menus` VALUES (368, 115, 2);
INSERT INTO `rbac_roles_menus` VALUES (369, 116, 2);
INSERT INTO `rbac_roles_menus` VALUES (370, 117, 2);
INSERT INTO `rbac_roles_menus` VALUES (371, 118, 2);
INSERT INTO `rbac_roles_menus` VALUES (372, 119, 2);
INSERT INTO `rbac_roles_menus` VALUES (373, 120, 2);
INSERT INTO `rbac_roles_menus` VALUES (374, 121, 2);
INSERT INTO `rbac_roles_menus` VALUES (375, 122, 2);
INSERT INTO `rbac_roles_menus` VALUES (376, 123, 2);
INSERT INTO `rbac_roles_menus` VALUES (377, 126, 2);
INSERT INTO `rbac_roles_menus` VALUES (378, 127, 2);
INSERT INTO `rbac_roles_menus` VALUES (379, 128, 2);
INSERT INTO `rbac_roles_menus` VALUES (380, 129, 2);
INSERT INTO `rbac_roles_menus` VALUES (381, 130, 2);
INSERT INTO `rbac_roles_menus` VALUES (382, 133, 2);
INSERT INTO `rbac_roles_menus` VALUES (383, 29, 3);
INSERT INTO `rbac_roles_menus` VALUES (384, 30, 3);
INSERT INTO `rbac_roles_menus` VALUES (385, 105, 3);

-- ----------------------------
-- Table structure for rbac_users
-- ----------------------------
DROP TABLE IF EXISTS `rbac_users`;
CREATE TABLE `rbac_users`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL COMMENT '用户名称',
  `user_email` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '用户邮箱',
  `user_password` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '用户密码',
  `user_salt` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '盐',
  `user_type` int(11) NULL DEFAULT NULL COMMENT '用户类型',
  `user_status` int(11) NULL DEFAULT NULL COMMENT '用户状态',
  `user_avatar` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '用户头像',
  `is_active` tinyint(1) NULL DEFAULT NULL,
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `update_time` int(11) NULL DEFAULT NULL COMMENT '修改时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `is_superman` int(1) NULL DEFAULT 0 COMMENT '是否超管',
  `nickname` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '用户昵称',
  `user_phone` bigint(12) NULL DEFAULT NULL COMMENT '用户手机',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `user_name`(`user_name`) USING BTREE,
  INDEX `ix_rbac_users_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 41 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_users
-- ----------------------------
INSERT INTO `rbac_users` VALUES (1, 'admin', 'admin@admin.com', '$2b$12$QMRyISgsT6SKeqT2mMsOKu8PdPfT4NgVApODu5oCvYo2SKAPSBiCG', 'O14noUxQ1PiJ', 0, 1, 'default.jpg', 1, 1688625788, 1688625753, '', 1, 'admin11', 18301201102);
INSERT INTO `rbac_users` VALUES (40, 'test', NULL, '$2b$12$MCNBKZ/ydQXE7LJUXmqEV.RuIqTmuu8sDQSgIRZQEgeDZ19sIdZb2', 'Hye0WnwMxxNz', 0, 1, 'default.jpg', 1, 1701842937, 1701842635, '', 0, 'test', NULL);

-- ----------------------------
-- Table structure for rbac_users_roles
-- ----------------------------
DROP TABLE IF EXISTS `rbac_users_roles`;
CREATE TABLE `rbac_users_roles`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `role_id` int(11) NULL DEFAULT NULL COMMENT '角色ID',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  INDEX `role_id`(`role_id`) USING BTREE,
  INDEX `ix_rbac_users_roles_id`(`id`) USING BTREE,
  CONSTRAINT `rbac_users_roles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `rbac_users` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `rbac_users_roles_ibfk_2` FOREIGN KEY (`role_id`) REFERENCES `rbac_roles` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8 COLLATE = utf8_bin ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of rbac_users_roles
-- ----------------------------
INSERT INTO `rbac_users_roles` VALUES (1, 40, 1);

-- ----------------------------
-- Table structure for safe_network_nat
-- ----------------------------
DROP TABLE IF EXISTS `safe_network_nat`;
CREATE TABLE `safe_network_nat`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户ID',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(320) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '备注',
  `dip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '目标IP',
  `dport` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '目标端口',
  `internal_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '内网IP',
  `internal_port` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '内网IP端口',
  `host_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '转发管理IP',
  `token` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '状态',
  `oidc_client_id` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'oidc_client_id',
  `oidc_client_secret` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'oidc_client_secret',
  `name` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_safe_network_nat_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for sys_dict
-- ----------------------------
DROP TABLE IF EXISTS `sys_dict`;
CREATE TABLE `sys_dict`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `lable` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'lable',
  `value` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'value',
  `title` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'title',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_sys_dict_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for sys_global
-- ----------------------------
DROP TABLE IF EXISTS `sys_global`;
CREATE TABLE `sys_global`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `index_logo` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '主页logo',
  `title` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'title',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `favicon` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '主页logo',
  `login_logo` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '登录logo',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_sys_global_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_global
-- ----------------------------
INSERT INTO `sys_global` VALUES (1, 'index', '恒云通', NULL, 'faicon', 'login');

-- ----------------------------
-- Table structure for sys_logs
-- ----------------------------
DROP TABLE IF EXISTS `sys_logs`;
CREATE TABLE `sys_logs`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NULL DEFAULT NULL COMMENT '用户id',
  `user_ip` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'Ip',
  `status` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'status',
  `type` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'type',
  `message` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT 'message',
  `create_time` int(11) NULL DEFAULT NULL COMMENT '创建时间',
  `code` int(11) NULL DEFAULT NULL COMMENT 'code',
  `instance` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL COMMENT '资源id',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_sys_logs_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_logs
-- ----------------------------
INSERT INTO `sys_logs` VALUES (1, 1, '192.168.162.198', 'Success', '用户登录', '登录成功', 1701840394, NULL, '');
INSERT INTO `sys_logs` VALUES (2, 40, '192.168.162.198', 'Success', '用户登录', '登录成功', 1701842955, NULL, '');

-- ----------------------------
-- Table structure for sys_seting
-- ----------------------------
DROP TABLE IF EXISTS `sys_seting`;
CREATE TABLE `sys_seting`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ix_sys_seting_id`(`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

SET FOREIGN_KEY_CHECKS = 1;
