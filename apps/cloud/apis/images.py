# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  images.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import time, uuid, os
from rich import print
from fastapi.encoders import jsonable_encoder
from fastapi import APIRouter, Depends, HTTPException, Form, UploadFile, Request
from db.database import get_db
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000
from utils.size_to import convert_size, download_url
from apps.common.depends import check_permission, get_active_user, get_user_filters

from ..cruds.instance import image_db
from ..schemas.schemas import PageList, DataInfo, DataDelete, CloudImageUpdate, CloudImageCreate
from .. import users_db
from ..services.image import cloud_image_service
from .libs import get_username

image_router = APIRouter(tags=['images'])


# image_router
@image_router.post("/image/list", dependencies=[Depends(check_permission(["vms:image:list"]))], summary="镜像列表")
async def image_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user), filters=Depends(get_user_filters)):
    filters = filters
    filters_exp = []
    if request_data.name:
        filters['name'] = request_data.name
    data = image_db.get_list(db=db, page=request_data.page, size=request_data.size, filters=filters, filters_exp=filters_exp, sort='-id')
    for i in data['dataList']:
        i.disabled = False
        if i.is_protected:
            i.disabled = True
        i.username = get_username(_user.id, db)
        file_size = convert_size(str(i.size) + 'B')[0]
        i.size = str(file_size['size']) + file_size['unit']
    return respon_200(data=data)


@image_router.post("/image/option/list", summary="镜像列表")
async def image_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    new_data = {}
    filters = {}
    filters_exp = []
    if not _user.is_superman and 'superman' not in _user.role_keys:
        filters_exp.append({'name': ['user_id', 'visibility'], 'exp': 'or_equal', 'value': [int(_user.id), 'public']})
    if request_data.name:
        filters['name'] = request_data.name
    data = image_db.get_list(db=db, page=0, size=request_data.size, filters=filters, sort='-id', filters_exp=filters_exp)
    for i in data['dataList']:
        if not i.os_type:
            i.os_type = 'other'
        if not i.os_type in new_data:
            new_data[i.os_type] = [i]
        else:
            new_data[i.os_type].append(i)
    return respon_200(data=new_data)


@image_router.post("/image/add", dependencies=[Depends(check_permission(["vms:image:add"]))], summary="镜像添加")
async def image_add(request_data: CloudImageCreate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    if request_data.image_source == 'upload':
        image_uuid = os.path.splitext(os.path.basename(request_data.image_source_value))[0]
        file_info = cloud_image_service.get_file_info(request_data.image_source_value)
    else:
        image_uuid = uuid.uuid1()
        file_path = f"/tmp/{image_uuid}.img"
        download_url(request_data.image_source_value, file_path)
        file_info = cloud_image_service.get_file_info(file_path)
    unit_result_disk = convert_size(file_info.get('disk_size'))
    unit_result_virtual = convert_size(file_info.get('virtual_size'))
    request_data.size = unit_result_disk[2]['size']
    request_data.min_size = unit_result_virtual[2]['size']
    request_data.disk_format = file_info.get('file_format')
    request_data.image_uuid = image_uuid
    request_data.user_id = _user.id
    request_data.status = 'active'
    image_db.create_one(db=db, obj_in=request_data)
    return respon_200(data='')


@image_router.post("/image/delete", dependencies=[Depends(check_permission(["vms:image:delete"]))], summary="镜像删除")
async def image_delete(request_data: DataDelete, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    # cloud_image_service.delete(request_data=request_data, db=db, user=_user, request=request)
    print(request_data.id)
    for id in request_data.ids:
        image_db.remove(db=db, id=int(id))
    return respon_200(data='data')


@image_router.post("/image/info", dependencies=[Depends(check_permission(["vms:image:info"]))], summary="镜像详情")
async def image_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = image_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@image_router.post("/image/update", dependencies=[Depends(check_permission(["vms:image:update"]))], summary="镜像更新")
async def image_update(request_data: CloudImageUpdate, request: Request, db=Depends(get_db), _user=Depends(get_active_user)):
    image_obj = image_db.get(db=db, id=request_data.id)
    image_db.update_one(db=db, db_obj=image_obj, obj_in=request_data)
    # cloud_image_service.update(request_data=request_data, db=db, user=_user, request=request)
    return respon_200(data="", msg='修改成功')


@image_router.post('/image/file/upload', summary="镜像文件上传")
async def file_upload_image(title: str = Form(None), file: UploadFile = Form(...)):
    _uuid = uuid.uuid1().hex
    cont = await file.read()
    with open(os.path.join('/tmp', _uuid + '.img'), 'wb') as f:
        f.write(cont)
    return respon_2000(data={'file_path': os.path.join('/tmp', _uuid + '.img')})
