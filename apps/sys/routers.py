# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  routers.py
@time   :  2023/6/29  21:36
@version:  1.0
@Desc   :  None
"""
from fastapi import APIRouter, Depends
from schemas import PageList
from db.database import get_db
from utils.response import respon_200

sys_router = APIRouter(tags=['sys'])


@sys_router.post("/sys/setting", summary="云主机列表")
async def seting_list(request_data: PageList, db=Depends(get_db)):
    return respon_200(data='data')
