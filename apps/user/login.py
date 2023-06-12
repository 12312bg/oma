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
from crud import users_db
from starlette.requests import Request
from core.schemas import ResultModel
from apps.common.schemas import Token, TokenDoc
from schemas import UserGetToken, UserRegister, UserList

from libs.response import respon_200, respon_2000
from core.security import depends
from core import create_access_token
from sqlalchemy.orm import Session
from libs.exception import ExceptionStatus
from libs.tools import check_ip
from core.config import settings
from models import Invitation, User, Company
from sqlalchemy import or_
from db.database import get_db

login_router = APIRouter(tags=['login:登录'])


# 文档登录
@login_router.post("/login/access-token", response_model=TokenDoc, summary="用户登录认证", include_in_schema=False)
async def login_access_token(db: Session = Depends(depends.get_db), form_data: OAuth2PasswordRequestForm = Depends()) -> Any:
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
async def login_get_token(user_data: UserGetToken, db: Session = Depends(depends.get_db)) -> Any:
    """用户认证获取token值"""
    user = users_db.authenticate(db, user_name=user_data.user_name, user_password=user_data.user_password)
    print(user)
    # 判断是否有该用户
    if not user:
        raise HTTPException(status_code=ExceptionStatus.CODE_4002_USER.get('code'), detail=ExceptionStatus.CODE_4002_USER.get('msg'))
    elif not users_db.is_active(user):
        # 判断是否激活
        raise HTTPException(status_code=ExceptionStatus.CODE_4003_USER.get('code'), detail=ExceptionStatus.CODE_4003_USER.get("msg"))
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token(user.id, expires_delta=access_token_expires)
    user_avatar = f"/api/v1/avatar/{user.user_avatar}"
    return respon_200(data={"access_token": token, "token_type": settings.TOKEN_TYPE, "user_id": user.id, 'user_avatar': user_avatar})


@login_router.post("/user/register", response_model=ResultModel[UserList], summary='用户注册')
async def user_register(request: Request, request_data: UserRegister, db=Depends(get_db)):
    """用户注册"""
    try:
        client_host = request.headers.get('x-real-ip', request.client.host)
        area = check_ip(client_host)
        area = area[2]
    except Exception:
        area = ""
    if db.query(User.id).filter(or_(User.user_name == request_data.user_name, User.user_email == request_data.user_email)).all():
        return respon_2000(data='', code=4402, msg="用户名称或邮箱已存在")
    code_obj = db.query(Invitation).filter(Invitation.code == request_data.user_code).first()
    if code_obj:
        if code_obj.user_id:
            return respon_2000(data='', code=4404, msg="邀请码无效")
        else:
            request_data.area = area
            db_user = users_db.register(db, user_data=request_data)
            code_obj.user_id = db_user.id
            db.add(code_obj)
            db.commit()
            db.refresh(code_obj)
            access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
            token = create_access_token(db_user.id, expires_delta=access_token_expires)
            user_avatar = f"/api/v1/avatar/{db_user.user_avatar}"
            data = {"access_token": token, "token_type": settings.TOKEN_TYPE, "user_id": db_user.id, 'user_avatar': user_avatar}
            return respon_2000(data=data)
    return respon_2000(data='', code=4404, msg="邀请码无效")


@login_router.post("/user/logoInfo", summary="获取logo")
async def login_user_check1(request: Request, db: Session = Depends(depends.get_db)) -> Any:
    port = request.headers.get('origin')
    url_port = port.split(':')[-1]
    logo_obj = db.query(Company).filter(Company.port == url_port).all()
    home_file_path = '/home/mrna/mrna/static/logos'
    data = {}
    if logo_obj:
        data['port'] = url_port
        for i in logo_obj:
            if i.logo_login:
                if os.path.exists(os.path.join(settings.REPORT_LOGO, i.logo_login)):
                    data['logo_login'] = "/api/v1/logo/" + i.logo_login
                if os.path.exists(os.path.join(home_file_path, i.logo_login)):
                    shutil.copy(os.path.join(home_file_path, i.logo_login), settings.REPORT_LOGO)
                    data['logo_login'] = "/api/v1/logo/" + i.logo_login
            if i.logo_header:
                if os.path.exists(os.path.join(settings.REPORT_LOGO, i.logo_header)):
                    data['logo_header'] = "/api/v1/logo/" + i.logo_header
                if os.path.exists(os.path.join(home_file_path, i.logo_header)):
                    shutil.copy(os.path.join(home_file_path, i.logo_header), settings.REPORT_LOGO)
                    data['logo_header'] = "/api/v1/logo/" + i.logo_header
            data['supportby'] = i.supportby
            data['describe'] = i.describe
    return respon_2000(data=data)
