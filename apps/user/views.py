#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routes.py
@Time    :   2023/06/09 15:20:00
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from libs.response import respon_200, respon_2000
from .crud import users_db
from .schemas import UserList, UserCreate
from libs.exception import ExceptionStatus
user_router = APIRouter(tags=['users'])
user_login_router = APIRouter(tags=['Users Login'])


@user_router.post("/user/list", summary="user list")
async def user_list(request_data: UserList, db=Depends(get_db)):
    raise HTTPException(status_code=44444, detail='ccccc')
    data = users_db.get_list(db=db)
    return respon_200(data=data)


@user_router.post("/user/add", summary="user add")
async def user_add(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


@user_router.post("/user/info", summary="user info")
async def user_inf(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


@user_router.post("/user/update", summary="user update")
async def user_update(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)


@user_login_router.post("/user/login", summary="user login")
async def user_login(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)
    return respon_200(data=data)
