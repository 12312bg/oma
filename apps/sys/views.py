from rich import print
import os
from fastapi import APIRouter, Depends, HTTPException, UploadFile
from db.database import get_db
from utils.response import respon_200, respon_2000
from .schemas import PageList, SysGlobalCreate
from .crud import syslog_db, global_db

sys_router = APIRouter(tags=['sys'])


@sys_router.post("/sys/logs/list", summary="系统日志列表==sys:logs:list")
async def user_list(request_data: PageList, db=Depends(get_db)):
    syslog_obj = syslog_db.get_list(db=db, page=0)
    return respon_200()


@sys_router.post("/sys/global/list", summary="系统信息==sys:global:list")
async def user_list(request_data: PageList, db=Depends(get_db)):
    syslog_obj = global_db.get_one(db=db, id=1)
    return respon_200(syslog_obj)


@sys_router.post("/sys/global/upload", summary="系统设置==sys:global:list")
async def user_list(request_data: SysGlobalCreate, db=Depends(get_db)):
    global_obj = global_db.get_list(db=db, page=0)
    return respon_200(global_obj)
