#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   login.py
@Time    :   2023/06/07 16:51:20
@Author  :   ears.lian
@Version :   1.0
@Desc    :   None
'''

import os
import shutil
from typing import Any
from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from starlette.responses import Response
from sqlalchemy import or_
from sqlalchemy.orm import Session
from starlette.requests import Request
from fastapi.encoders import jsonable_encoder
from apps.common.schemas import ResultModel
from apps.common.schemas import Token, TokenDoc
from apps.common.security import create_access_token
from apps.common.depends import get_db
from utils.exception import ExceptionStatus
from utils.response import respon_200, respon_2000

from core.config import settings
from .crud import users_db
from .schemas import UserGetToken, UserRegister, UserList
from .models import User
from utils.handle_cookie import set_cookie
from apps.common.depends import insert_log

login_router = APIRouter(tags=['login:登录'])


# 文档登录
@login_router.post("/login/access-token", response_model=TokenDoc, summary="用户登录认证", include_in_schema=False)
async def login_access_token(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()) -> Any:
    user = users_db.authenticate(db, user_name=form_data.username, user_password=form_data.password)
    if not user:
        raise HTTPException(status_code=ExceptionStatus.CODE_4004_USER['code'], detail=ExceptionStatus.CODE_4004_USER['msg'])
    elif not users_db.is_active(user):
        raise HTTPException(status_code=ExceptionStatus.CODE_4003_USER['code'], detail=ExceptionStatus.CODE_4003_USER['msg'])
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(user.id, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "Bearer"}


# 前端登录
@login_router.post("/login/token", response_model=ResultModel[Token], summary="获取token")
async def login_get_token(user_data: UserGetToken, request: Request, db: Session = Depends(get_db)) -> Any:
    """用户认证获取token值"""
    print(jsonable_encoder(user_data))
    # user = users_db.get(db=db,id=1)
    user = users_db.authenticate(db, user_name=user_data.user_name, user_password=user_data.user_password)
    # 判断是否有该用户
    if not user:
        raise HTTPException(status_code=ExceptionStatus.CODE_4002_USER.get('code'), detail=ExceptionStatus.CODE_4002_USER.get('msg'))
    elif not users_db.is_active(user):
        # 判断是否激活
        raise HTTPException(status_code=ExceptionStatus.CODE_4003_USER.get('code'), detail=ExceptionStatus.CODE_4003_USER.get("msg"))
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(user.id, expires_delta=access_token_expires)
    user_avatar = f"/api/v1/avatar/{user.user_avatar}"
    # set_cookie(user.user_name, response, user)
    insert_log(request, user, data={'type': '用户登录', 'message': '登录成功', 'status': 'Success'})
    return respon_200(
        data={"access_token": token, "token_type": settings.TOKEN_TYPE, "user_id": user.id,
              'user_avatar': user_avatar, 'user_name': user.user_name})
