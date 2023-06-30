#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : user table
import time
from sqlalchemy import Boolean, Column, Integer, String, DateTime, text, Table, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, backref

Base = declarative_base()

user_role_table = Table(
    "sys_user_role", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("user_id", Integer, ForeignKey("sys_users.id"), comment="用户ID"),
    Column("role_id", Integer, ForeignKey("sys_roles.id"), comment="角色ID"),
)
user_menu_table = Table(
    "sys_user_menu", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("user_id", Integer, ForeignKey("sys_users.id"), comment="用户ID"),
    Column("menu_id", Integer, ForeignKey("sys_menu.id"), comment="菜单ID"),
)

role_premission_table = Table(
    "sys_role_permisson", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("permission_id", Integer, ForeignKey("sys_permission.id"), comment="权限ID"),
    Column("role_id", Integer, ForeignKey("sys_roles.id"), comment="角色ID")
)


class Menu(Base):
    """
    菜单
    """
    __tablename__ = "sys_menu"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(32), comment='菜单名')
    icon = Column(String(32), comment='图标')
    view_path = Column(String(32), comment='链接地址')
    is_frame = Column(Integer, comment='是否外部菜单,外连接')
    is_cache = Column(Integer, comment='是否缓存')
    visible = Column(Integer, comment='是否显示')
    spread = Column(Integer, comment='展开')
    hidden = Column(Integer, comment='是否隐藏')
    status = Column(Integer, comment='状态')
    sort = Column(Integer, comment='显示顺序')
    type = Column(Integer, comment='菜单类型')
    component = Column(String(32), comment='组件路径')
    pid = Column(String(32), comment='父菜单')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')


class Permission(Base):
    """
    权限
    """
    __tablename__ = "sys_permission"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(32), comment='权限名')
    method = Column(String(32), comment='方法')
    api_url = Column(String(32), comment='api_url地址')
    web_url = Column(String(32), comment='web_url地址')
    identification = Column(String(32), comment='权限标识')
    visible = Column(Integer, comment='是否显示')
    menu_id = Column(Integer, comment='菜单ID')
    sort = Column(Integer, comment='显示顺序')
    status = Column(Integer, comment='状态')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')
    permission_roles = relationship('Role', secondary=role_premission_table, back_populates='role_permissions')


class Role(Base):
    """
    角色
    """
    __tablename__ = "sys_roles"
    Column(String(32), comment='显示顺序')
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(32), comment='角色名')
    role_key = Column(String(32), comment='角色key')
    status = Column(Integer, comment='状态')
    sort = Column(Integer, comment='显示顺序')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')
    # users = relationship("User", secondary=user_role_table, back_populates="roles")
    role_permissions = relationship("Permission", secondary=role_premission_table, back_populates="permission_roles", lazy='joined')


class User(Base):
    """用户表"""
    __tablename__ = "sys_users"
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(50), nullable=False, comment='用户名称')
    user_email = Column(String(32), comment='用户邮箱')
    user_password = Column(String(100), comment='用户密码')
    user_salt = Column(String(100), comment='盐')
    user_type = Column(Integer, default=0, comment='用户类型')
    user_status = Column(Integer, default=1, comment='用户状态')
    user_avatar = Column(String(255), default='default01.jpg', comment='用户头像')
    is_active = Column(Boolean, default=True)
    create_time = Column(Integer, default=int(time.time()), comment='创建时间')
    update_time = Column(Integer, default=int(time.time()), comment='修改时间')
    remark = Column(String(320), comment='备注')
    # roles = relationship("Role", secondary=user_role_table, back_populates="users", lazy='joined')
    menus = relationship("Menu", secondary=user_menu_table, backref='menu_users', lazy='joined')

    def to_dict(self):
        model_dict = dict(self.__dict__)
        del model_dict['_sa_instance_state']
        return model_dict


class UserRoleLink(Base):
    __table__ = user_role_table


class RolePermissionLink(Base):
    __table__ = role_premission_table


class UserMenuLink(Base):
    __table__ = user_menu_table
# Base.metadata.create_all(engine)
