#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 依赖项
from jose import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import ValidationError
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder

from apps.user.crud import users_db
from apps.user.models import User
from apps.common.schemas import TokenPayload
from apps.common.security import ALGORITHM
from db.database import get_db
from core import settings

reusable_oauth2 = OAuth2PasswordBearer(tokenUrl=f"{settings.API_STR}/login/access-token")


# 得到当前用户
def get_auth_user(db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        token_data = TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(status_code=4030, detail="Could not validate credentials")
    user = users_db.get(db, id=token_data.user_id)
    if not user:
        raise HTTPException(status_code=4040, detail="User not found")
    return user


# 是否管理员
def is_admin(current_user: User = Depends(get_auth_user)) -> User:
    if current_user.user_type == 1:
        return current_user
    else:
        raise HTTPException(status_code=4030, detail="没有权限")


# 得到当前登录用户
def get_active_user(current_user: User = Depends(get_auth_user)) -> User:
    if not users_db.is_active(current_user):
        raise HTTPException(status_code=4010, detail="用户已禁用！！！")
    return current_user


def get_current_active_superuser(current_user: User = Depends(get_auth_user)) -> User:
    """得到当前超级用户"""
    if not users_db.is_superuser(current_user):
        raise HTTPException(status_code=4001, detail="这个用户没有足够的权限！！！")
    return current_user
