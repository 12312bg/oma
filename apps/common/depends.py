#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 依赖项
from jose import jwt
import time, json, os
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
from apps.common.schemas import TokenPayload, UserInfo
from apps.common.security import ALGORITHM
from apps.openstack.crud import resource_db
from apps.sys.crud import syslog_db
from utils.exception import ExceptionStatus
from db.database import get_db, get_dbs
from libs.tools import read_pem_public_key, verify_license, get_serial_number
from core import settings

reusable_oauth2 = OAuth2PasswordBearer(tokenUrl=f"{settings.API_STR}/login/access-token")
db = Annotated[Session, Depends(get_db)]


# 得到当前用户
def get_auth_user(db: Session = Depends(get_db), token: str = Depends(reusable_oauth2)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        token_data = TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(status_code=4030, detail="Could not validate credentials")
    user = users_db.get_one(db, id=token_data.user_id)
    if not user:
        raise HTTPException(status_code=4040, detail="User not found")
    permissions = []
    role_keys = []
    for role in user.user_roles:
        role_keys.append(role.role_key)
        for menu in role.role_menus:
            menu_permissions = menu.menu_permissions
            for permission in menu_permissions:
                permissions.append(permission.identification)
    user.permissions = list(set(permissions))
    user.role_keys = role_keys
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


def get_user_filters(current_user: UserInfo = Depends(get_active_user)):
    filters = {}
    if not current_user.is_superman and 'superman' not in current_user.role_keys:
        filters['user_id'] = current_user.id
    return filters


UserActive = Annotated[UserInfo, Depends(get_active_user)]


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
        return _user
    except NotFoundError:
        raise ''
    except AssertionError as e:
        raise ''


CheckCookie = Annotated[User, Depends(check_cookie)]


def check_permission(permission: list[str] | None = None):
    """ 校验权限code -- 鉴权"""

    def wrapper(request: Request, db: db, current_user: UserActive):
        if current_user.is_superman or 'superman' in current_user.role_keys:
            return current_user
        if not permission:
            raise HTTPException(status_code=ExceptionStatus.CODE_4007_USER['code'], detail=ExceptionStatus.CODE_4007_USER['msg'])
        else:
            if not set(permission).issubset(set(current_user.permissions)):
                raise HTTPException(status_code=ExceptionStatus.CODE_4007_USER['code'], detail=ExceptionStatus.CODE_4007_USER['msg'])
        return current_user

    return wrapper


def filter_user_role(user):
    """基于用户角色筛选"""
    filters = {}
    return filters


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


def get_verify_license():
    license_dict = {}
    signature_str = ''
    tag = False
    if os.path.isfile(os.path.join(settings.BASE_PATH, 'license', 'license')):
        file = open(os.path.join(settings.BASE_PATH, 'license', 'license'), 'r')
        lines = file.readlines()
        file.close()
        for line in lines:
            line = line.strip()
            key, value = line.split(":")
            if key == 'sign':
                signature_str = value
            else:
                license_dict[key] = value
        public_key = read_pem_public_key(os.path.join(settings.BASE_PATH, 'license', 'public_key.pem'))
        ret = verify_license(json.dumps(license_dict), signature_str, public_key)
        if ret:
            if license_dict['SN'] == get_serial_number():
                tag = True
    return tag
