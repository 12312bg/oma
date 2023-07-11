# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  init_db.py
@time   :  2023/7/5  18:23
@version:  1.0
@Desc   :  None
"""
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from core.config import settings
from apps.user.models import Base, User, Role, Menu
from utils.custom_log import my_logger

# 文档中介绍了四种 创建会话 的方式: https://docs.sqlalchemy.org/en/20/orm/session_basics.html

# 创建表引擎
engine = create_engine(
    url=settings.DATABASE_URI,  # 数据库uri
    echo=settings.DATABASE_ECHO,  # 是否打印日志
    pool_pre_ping=True,  # 每次连接前都会检查连接是否有效
)

# 会话创建器
SessionLocal = sessionmaker(engine, expire_on_commit=False, autoflush=False)


def init_table(is_drop: bool = True):
    """ 创建 database 下的所有表 """
    if is_drop:
        drop_table()
    try:
        Base.metadata.create_all(engine)
        my_logger.info("创建表成功!!!")
    except Exception as e:
        my_logger.error(f"创建表失败!!! -- 错误信息如下:\n{e}")


def drop_table():
    """ 删除 database 下的所有表 """
    try:
        Base.metadata.drop_all(engine)
        my_logger.info("删除表成功!!!")
    except Exception as e:
        my_logger.error(f"删除表失败!!! -- 错误信息如下:\n{e}")


def init_data():
    """ 初始化表数据 """
    
    with SessionLocal() as session:
        user1 = User(user_name="admin", user_password="admin", user_email="admin@admin.com", user_avatar="default.jpg", is_superman=1)
        role1 = Role(name="老师", role_key="teacher", remark="老师用户")
        role2 = Role(name="管理员", role_key="admin", remark="管理员用户")
        role3 = Role(name="学生", role_key="teacher", remark="学生用户")
        menu1 = Menu(name="菜单管理", type=0, pid=0, icon="VBr0B.png", web_url="/menu", api_url="/menu", component="menus/index", create_time=int(time.time()), sort=1)
        session.add_all([
            user1,
            role1, role2, role3,
            menu1,
        ])

        session.commit()
