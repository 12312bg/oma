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


class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    user_avatar: str


class TokenDoc(BaseModel):
    access_token: str


class TokenAdmin(BaseModel):
    access_token: str
    token_type: str


class TokenPayload(BaseModel):
    user_id: Optional[int] = None
