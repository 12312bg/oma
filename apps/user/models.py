#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : user table
import time
from sqlalchemy import Boolean, Column, Integer, String, Table, ForeignKey, SmallInteger, Text, BigInteger
from sqlalchemy.orm import relationship, backref, DeclarativeBase, mapped_column, Mapped
from db.database import Base

users_roles_table = Table(
    "rbac_users_roles", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("user_id", Integer, ForeignKey("rbac_users.id"), comment="用户ID"),
    Column("role_id", Integer, ForeignKey("rbac_roles.id"), comment="角色ID"),
)
roles_menus_table = Table(
    "rbac_roles_menus", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("menu_id", Integer, ForeignKey("rbac_menu.id"), comment="菜单ID"),
    Column("role_id", Integer, ForeignKey("rbac_roles.id"), comment="角色ID")
)
menus_premission_table = Table(
    "rbac_menus_permissions", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("menus_id", Integer, ForeignKey("rbac_menu.id"), comment="菜单ID"),
    Column("permission_id", Integer, ForeignKey("rbac_permission.id"), comment="权限ID"),
)

user_group_table = Table(
    "rbac_group_user", Base.metadata,
    Column('id', Integer, primary_key=True, index=True),
    Column("user_id", Integer, ForeignKey("rbac_users.id"), comment="用户ID"),
    Column("group_id", Integer, ForeignKey("rbac_group.id"), comment="组ID"),
)


class Permission(Base):
    """
    权限
    """
    __tablename__ = "rbac_permission"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(320), comment='权限名')
    method = Column(String(320), comment='方法')
    api_url = Column(String(320), comment='api_url地址')
    web_url = Column(String(320), comment='web_url地址')
    identification = Column(String(320), unique=True, comment='权限标识')
    visible = Column(Integer, comment='是否显示')
    menu_id = Column(Integer, comment='菜单ID')
    sort = Column(Integer, comment='显示顺序')
    status = Column(Integer, comment='状态')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')
    type = Column(Integer, comment='菜单类型')
    pid = Column(Integer, default=0, comment='父菜单')

    # permission_menus = relationship('Menu', secondary=menus_premission_table, backref='menu_permissions')
    def to_dict(self):
        model_dict = dict(self.__dict__)
        del model_dict['_sa_instance_state']
        return model_dict


class Menu(Base):
    """
    菜单
    """
    __tablename__ = "rbac_menu"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(320), comment='菜单名')
    icon = Column(String(320), comment='图标')
    view_path = Column(String(320), comment='链接地址')
    title = Column(String(320), comment='路由名称')
    redirect = Column(String(320), comment='路由名称')
    is_frame = Column(Integer, default=0, comment='是否外部菜单,外连接')
    is_cache = Column(Integer, default=0, comment='是否缓存')
    visible = Column(Integer, default=1, comment='是否显示')
    spread = Column(Integer, default=0, comment='展开')
    hidden = Column(Integer, default=0, comment='是否隐藏')
    status = Column(Integer, default=0, comment='状态')
    sort = Column(Integer, comment='显示顺序')
    type = Column(Integer, comment='菜单类型')
    api_url = Column(String(320), comment='api_url地址')
    web_url = Column(String(320), comment='web_url地址')
    component = Column(String(320), comment='组件路径')
    pid = Column(Integer, default=0, comment='父菜单')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')
    menu_permissions = relationship('Permission', secondary=menus_premission_table, backref='permission_menus', lazy='joined', cascade='save-update')

    # menu_roles = relationship('Role', secondary=roles_menus_table, back_populates='role_menus')
    def to_dict(self):
        model_dict = dict(self.__dict__)
        del model_dict['_sa_instance_state']
        return model_dict


class Role(Base):
    """
    角色
    """
    __tablename__ = "rbac_roles"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(32), comment='角色名')
    role_key = Column(String(32), comment='角色key')
    status = Column(Integer, comment='状态')
    sort = Column(Integer, comment='显示顺序')
    create_time = Column(Integer, comment='创建时间')
    remark = Column(String(320), comment='备注')
    role_menus = relationship("Menu", secondary=roles_menus_table, backref="menu_roles", lazy='joined', cascade='save-update')

    # role_users = relationship("User", secondary=users_roles_table, back_populates="user_roles")
    def to_dict(self):
        model_dict = dict(self.__dict__)
        del model_dict['_sa_instance_state']
        return model_dict


class User(Base):
    """用户表"""
    __tablename__ = "rbac_users"
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(350), unique=True, nullable=False, comment='用户名称')
    nickname = Column(String(350), comment='用户昵称')
    user_email = Column(String(320), comment='用户邮箱')
    user_phone = Column(BigInteger, comment='用户手机')
    user_password = Column(String(300), comment='用户密码')
    user_salt = Column(String(300), comment='盐')
    user_type = Column(Integer, default=0, comment='用户类型')
    user_status = Column(Integer, default=1, comment='用户状态')
    user_avatar = Column(String(255), default='default.jpg', comment='用户头像')
    is_active = Column(Boolean, default=True)
    is_superman = Column(Integer, default=0, comment='是否超管')
    create_time = Column(Integer, default=int(time.time()), comment='创建时间')
    update_time = Column(Integer, default=int(time.time()), comment='修改时间')
    remark = Column(String(320), default='', comment='备注')
    user_roles = relationship("Role", secondary=users_roles_table, backref="role_users", lazy='joined')

    def to_dict(self):
        model_dict = dict(self.__dict__)
        del model_dict['_sa_instance_state']
        return model_dict


class Groups(Base):
    __tablename__ = "rbac_group"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(32), comment='组名称')
    type = Column(String(32), comment='组名称')


class UserRoleLink(Base):
    __table__ = users_roles_table


class RoleMenusLink(Base):
    __table__ = roles_menus_table


class MenuPermissionLink(Base):
    __table__ = menus_premission_table


class UserGroupLink(Base):
    __table__ = user_group_table
