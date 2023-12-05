/*
 Navicat Premium Data Transfer

 Source Server         : 172.16.12.20
 Source Server Type    : MySQL
 Source Server Version : 50744
 Source Host           : 172.16.12.20:3306
 Source Schema         : oma

 Target Server Type    : MySQL
 Target Server Version : 50744
 File Encoding         : 65001

 Date: 05/12/2023 11:20:10
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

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

SET FOREIGN_KEY_CHECKS = 1;
