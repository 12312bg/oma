#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routes.py
@Time    :   2023/06/09 15:20:00
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
from fastapi import APIRouter, Depends
from db.database import get_db
from libs.response import respon_200, respon_2000
from .crud import users_db
from .schemas import UserList, UserCreate

user_router = APIRouter(tags=['user'])


@user_router.post("/user/list", summary="user list")
async def server_info(request_data: UserList, db=Depends(get_db)):
    data = users_db.get_list(db=db)
    return respon_200(data=data)


@user_router.post("/user/add", summary="user list")
async def user_add(request_data: UserCreate, db=Depends(get_db)):
    data = users_db.create(db=db, user_data=request_data)

    return respon_200(data=data)
