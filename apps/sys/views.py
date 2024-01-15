from rich import print
import os
from fastapi import APIRouter, Depends, HTTPException, UploadFile, Form
from db.database import get_db
from utils.response import respon_200, respon_2000
from .schemas import PageList, DataDelete, SysGlobalCreate, SysDictThemeCreate, SysDictThemeUpdate
from .crud import syslog_db, global_db, dict_theme_db, dict_title_db
from apps.user.crud import users_db
from core.config import settings
from apps.common.depends import check_permission, get_active_user

sys_router = APIRouter(tags=['sys'])


@sys_router.post("/sys/logs/list", summary="系统日志列表==sys:logs:list")
async def sys_logs_list(request_data: PageList, db=Depends(get_db)):
    filters = {}
    if request_data.type:
        filters['type'] = request_data.type
    if request_data.instance:
        filters['instance'] = request_data.instance
    syslog_obj = syslog_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, sort='-id')
    for i in syslog_obj['dataList']:
        i.username = ""
        user_obj = users_db.get_one(db=db, id=i.user_id)
        if user_obj:
            i.username = user_obj.user_name
    return respon_200(data=syslog_obj)


@sys_router.post("/sys/global/list", summary="系统信息==sys:global:list")
async def user_list(request_data: PageList, db=Depends(get_db)):
    syslog_obj = global_db.get_one(db=db, id=1)
    if syslog_obj.favicon:
        syslog_obj.favicon = os.path.join(settings.API_STR, 'global', syslog_obj.favicon)
    if syslog_obj.index_logo:
        syslog_obj.index_logo = os.path.join(settings.API_STR, 'global', syslog_obj.index_logo)
    if syslog_obj.login_logo:
        syslog_obj.login_logo = os.path.join(settings.API_STR, 'global', syslog_obj.login_logo)
    return respon_200(data=syslog_obj)


@sys_router.post("/sys/global/update", summary="系统设置==sys:global:update")
async def sys_global_update(request_data: SysGlobalCreate, db=Depends(get_db)):
    syslog_obj = global_db.get_one(db=db, id=1)
    global_obj = global_db.update_one(db=db, db_obj=syslog_obj, obj_in={'title': request_data.title})
    return respon_200(data=global_obj)


@sys_router.post('/sys/logo/upload', summary="logo文件上传")
async def file_upload_info(title: str = Form(None), file: UploadFile = Form(...), db=Depends(get_db)):
    file_dir = settings.LOGO_PATH
    file_name = title + '.' + file.filename.split('.')[-1]
    sys_obj = global_db.get_one(db=db, id=1)
    if title == 'logo':
        global_db.update_one(db=db, db_obj=sys_obj, obj_in={'index_logo': file_name, 'login_logo': file_name})
    elif title == "favicon":
        global_db.update_one(db=db, db_obj=sys_obj, obj_in={'favicon': file_name})
    cont = await file.read()
    with open(os.path.join(file_dir, file_name), 'wb') as f:
        f.write(cont)
    return respon_200(data='')


@sys_router.post('/sys/license/upload', summary="logo文件上传")
async def license_upload(title: str = Form(None), file: UploadFile = Form(...), db=Depends(get_db)):
    cont = await file.read()
    print(settings.BASE_PATH)
    with open(os.path.join(settings.BASE_PATH, 'license', 'license'), 'wb') as f:
        f.write(cont)
    return respon_200(data='')


@sys_router.post("/sys/version/update", summary="系统设置==sys:global:update")
async def sys_version_update(request_data: SysGlobalCreate, db=Depends(get_db)):
    try:
        cmd = 'curl --max-time 10 http://49.232.232.33/111100000222203333/update.sh | bash -s 2'
        os.system(cmd)
    except:
        pass
    return respon_200(data='')


@sys_router.post('/sys/dict/theme/list', dependencies=[Depends(check_permission(["sys:dict:list"]))], summary="字典列表")
async def dict_theme_list(request_data: PageList, db=Depends(get_db)):
    theme_obj = dict_theme_db.get_list(db=db, page=request_data.page, size=request_data.size)
    print(request_data)
    return respon_200(data=theme_obj)


@sys_router.post('/sys/dict/theme/add', dependencies=[Depends(check_permission(["sys:dict:add"]))], summary="字典列表")
async def dict_theme_list(request_data: SysDictThemeCreate, db=Depends(get_db)):
    theme_obj = dict_theme_db.create_one(db=db, obj_in=request_data)
    print(request_data)
    return respon_200(data=theme_obj, msg='添加成功')


@sys_router.post('/sys/dict/theme/update', dependencies=[Depends(check_permission(["sys:dict:update"]))], summary="字典列表")
async def dict_theme_list(request_data: PageList, db=Depends(get_db)):
    theme_obj = dict_theme_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=theme_obj)


@sys_router.post('/sys/dict/theme/delete', dependencies=[Depends(check_permission(["sys:dict:update"]))], summary="字典列表")
async def dict_theme_list(request_data: PageList, db=Depends(get_db)):
    theme_obj = dict_theme_db.get_list(db=db, page=request_data.page, size=request_data.size)
    return respon_200(data=theme_obj)
