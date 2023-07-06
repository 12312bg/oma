# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  orm_base.py
@time   :  2023/7/5  19:46
@version:  1.0
@Desc   :  None
"""
import time
import re
from sqlalchemy import Boolean, Column, Integer, String, func, text, Table, ForeignKey, SmallInteger, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, backref, DeclarativeBase, mapped_column, Mapped, declared_attr, column_property


class CommonMixin:
    """ 公共元素类 | 详见[4] """
    remark: Mapped[str] = mapped_column(Text, insert_default='', comment="描述")
    create_time: Mapped[int] = mapped_column(SmallInteger, insert_default=int(time.time()), comment="创建时间")
    update_time: Mapped[int] = mapped_column(SmallInteger, insert_default=int(time.time()), onupdate=int(time.time()), comment="更新时间")
