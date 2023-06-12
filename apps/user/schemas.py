#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   schemas.py
@Time    :   2023/06/09 11:19:10
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''


from typing import Optional
from pydantic import BaseModel, Field, Required


class UserCreate(BaseModel):
    """user add"""
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    remark: Optional[str] = None


class UserUpdate(BaseModel):
    """user UserUpdate"""
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    remark: Optional[str] = None


class UserRegister(BaseModel):
    """user UserRegister"""
    user_name: str
    user_email: str
    user_password: str


class UserList(BaseModel):
    page: int = 1
    limit: int = 10


class UserGetToken(BaseModel):
    user_name: str
    user_password: str
    user_email: Optional[str]
