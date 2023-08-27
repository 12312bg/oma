#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 依赖项
from jose import jwt
import time
from typing import Annotated
from redis_om import NotFoundError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import ValidationError
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder
from starlette.requests import Request
from apps.user.crud import users_db
from apps.user.models import User
from apps.user.schemas import UserInfo
from apps.common.schemas import TokenPayload
from apps.common.security import ALGORITHM
from db.database import get_db, get_dbs
from core import settings
from . import resource_db
from apps.sys.crud import syslog_db
from utils.exception import ExceptionStatus

reusable_oauth2 = OAuth2PasswordBearer(tokenUrl=f"{settings.API_STR}/login/access-token")
db = Annotated[Session, Depends(get_db)]


# 得到当前用户
def get_auth_user(db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        token_data = TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(status_code=4030, detail="Could not validate credentials")
    user = users_db.get(db, id=token_data.user_id)
    permissions = []
    for role in user.user_roles:
        for menu in role.role_menus:
            menu_permissions = menu.menu_permissions
            for permission in menu_permissions:
                permissions.append(permission.identification)
    user.permissions = list(set(permissions))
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


UserActive = Annotated[User, Depends(get_active_user)]


def get_current_active_superuser(current_user: User = Depends(get_auth_user)) -> User:
    """得到当前超级用户"""
    if not users_db.is_superuser(current_user):
        raise HTTPException(status_code=4001, detail="这个用户没有足够的权限！！！")
    return current_user


def check_cookie(request: Request, db: db):
    """ 校验cookie -- 认证"""
    print(request.get('path'))
    if request.get("path") in settings.COOKIE_NOT_CHECK:  # 不校验Cookie
        return
    session = request.cookies.get(settings.COOKIE_KEY)
    print('session', request.cookies)
    try:
        _user = ''
        # _user = User.get(session)
        # user_obj = user_crud.get(db, _user.id)  # noqa
        # assert user_obj, "用户不存在"  # 判断 user_obj 是否存在
        # old_user = UserInfo(**_user.dict())  # 旧用户信息
        # new_user = UserInfo.from_orm(user_obj)  # 新用户信息
        # assert old_user.version == new_user.version, "用户权限变更"  # 判断用户权限是否变更
        # assert old_user.dict() == new_user.dict(), "用户信息变更"  # 判断用户信息是否变更
        return _user
    except NotFoundError:
        raise ''
    except AssertionError as e:
        raise ''


CheckCookie = Annotated[User, Depends(check_cookie)]


def check_permission(permission: list[str] | None = None):
    """ 校验权限code -- 鉴权"""

    def wrapper(request: Request, db: db, current_user: UserActive):
        # print(jsonable_encoder(current_user))
        if current_user.id == 1:
            # pass
            return current_user

        if not permission:
            # pass
            # resource = resource_crud.get_resource_by_url(db, request.get("path").replace(settings.API_PREFIX, ""))
            # if resource and resource.permission_code not in _user.permission_codes:  # 查不到资源, 表示不需要权限
            raise HTTPException(status_code=ExceptionStatus.CODE_4007_USER['code'], detail=ExceptionStatus.CODE_4007_USER['msg'])
        else:
            print(request._body)
            print(request.client)
            print(permission)
            if not set(permission).issubset(set(current_user.permissions)):
                raise HTTPException(status_code=ExceptionStatus.CODE_4007_USER['code'], detail=ExceptionStatus.CODE_4007_USER['msg'])
        return current_user

    return wrapper


def check_resource(user, request):
    resource_db.get_filter(db=db, filters={'user_id': user.id})
    return True


def insert_logs(request: Request, user, permission):
    db = get_dbs()
    data = {
        "user_ip": request.headers.get('x-real-ip', request.client.host),
        "user_id": user.id
    }
    if 'vms:instance:list' in permission:
        data['type'] = "云主机管理"
        data['message'] = "云主机添加"
        data['status'] = 'Success'
        data['create_time'] = int(time.time())
        log = syslog_db.create_one(db=db, obj_in=data)
    db.close()
    return ''


def insert_log(request: Request, user, data):
    """
    :param request: 
    :param user: 
    :param data: {'type':'','message':'',status}
    :return: 
    """
    try:
        db = get_dbs()
        new_data = {
            "user_ip": request.headers.get('x-real-ip', request.client.host),
            "user_id": user.id,
            'create_time': int(time.time()),
            "type": '--',
            "message": '--',
            "status": "info",
            'instance': ""
        }
        for i in data:
            new_data[i] = data[i]
        log = syslog_db.create_one(db=db, obj_in=new_data)
        db.close()
        return log
    except Exception as e:
        print(e)
