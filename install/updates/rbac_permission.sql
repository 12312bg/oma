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

 Date: 05/12/2023 11:20:24
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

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
INSERT INTO `rbac_permission` VALUES (36, '系统日志', 'POST', NULL, NULL, 'system:log', NULL, NULL, 0, 0, 1689678313, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (38, '查看', 'POST', NULL, NULL, 'vms:instance:list', NULL, NULL, 0, 0, 1690010450, NULL, 8, 2);
INSERT INTO `rbac_permission` VALUES (39, '查看', 'POST', NULL, NULL, 'vms:image:list', NULL, NULL, 0, 0, 1690010450, NULL, 24, 1);
INSERT INTO `rbac_permission` VALUES (41, '查看', 'POST', NULL, NULL, 'vms:volume:list', NULL, NULL, 0, 0, 1690010450, NULL, 30, 1);
INSERT INTO `rbac_permission` VALUES (42, '查看', 'POST', NULL, NULL, 'rbac:user:list', NULL, NULL, 0, 0, 1690010450, NULL, 31, 1);
INSERT INTO `rbac_permission` VALUES (43, '查看', 'POST', NULL, NULL, 'rbac:role:list', NULL, NULL, 0, 0, 1690010450, NULL, 32, 1);
INSERT INTO `rbac_permission` VALUES (44, '查看', 'POST', NULL, NULL, 'rbac:permission:list', NULL, NULL, 0, 0, 1690010450, NULL, 33, 1);
INSERT INTO `rbac_permission` VALUES (45, '查看', 'POST', NULL, NULL, 'rbac:menu:list', NULL, NULL, 0, 0, 1690010450, NULL, 34, 1);
INSERT INTO `rbac_permission` VALUES (46, '查看', 'POST', NULL, NULL, 'vms:host:list', NULL, NULL, 0, 0, 1690010450, NULL, 35, 1);
INSERT INTO `rbac_permission` VALUES (47, '查看', 'POST', NULL, NULL, 'system:log:list', NULL, NULL, 0, 0, 1690010450, NULL, 36, 1);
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
INSERT INTO `rbac_permission` VALUES (73, '系统配置', 'POST', NULL, NULL, 'system:set', NULL, NULL, 0, 0, 1690277327, NULL, 0, 1);
INSERT INTO `rbac_permission` VALUES (74, '查看', 'POST', NULL, NULL, 'system:set:list', NULL, NULL, 0, 0, 1690277327, NULL, 73, 2);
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

SET FOREIGN_KEY_CHECKS = 1;
