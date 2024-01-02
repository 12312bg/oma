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
from fastapi import APIRouter, Depends, HTTPException, Form, UploadFile
from db.database import get_db
from utils.tools import random_str, run_in_background
from utils.response import respon_200, respon_2000
from utils.exception import ExceptionStatus
from ..crud import image_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackImageUpdate, OpenstackImageCreate
from apps.openstack.active.active_wait import wait_image_import
from apps.common.depends import check_permission, get_active_user, get_user_filters
from apps.openstack.active.image import image_actives
from apps.user.crud import users_db
from ..openstakapis import get_openstacksdk
from core.config import settings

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
            i.disabled = False
        i.username = '-'
        user_obj = users_db.get_one(db=db, id=i.user_id)
        if user_obj:
            i.username = user_obj.user_name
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
async def image_add(request_data: OpenstackImageCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    request_data.image_type = "Image"
    if request_data.hw_boot_menu:
        hw_boot_menu = 'true'
    else:
        hw_boot_menu = 'false'
    image_params = {
        "name": request_data.name,
        "container_format": request_data.container_format,
        "disk_format": request_data.disk_format,
        "visibility": request_data.visibility,
        "hw_disk_bus": request_data.hw_disk_bus,
        "hw_vif_model": request_data.hw_vif_model,
        "hw_video_model": request_data.hw_video_model,
        "hw_firmware_type": request_data.hw_firmware_type,
        "hw_cdrom_bus": request_data.hw_cdrom_bus,
        "hw_boot_menu": hw_boot_menu,
        "os_type": request_data.os_type,
        "os_distro": request_data.os_distro,
        "os_version": request_data.os_version,
        "hw_qemu_guest_agent": request_data.hw_qemu_guest_agent,
        "hw_scsi_model": request_data.hw_scsi_model,
        "allow_duplicates": True,
    }
    if request_data.image_soure == 'url':
        image = opensdk.create_image(url=request_data.image_soure_value, **image_params)
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        request_data.image_uuid = image.id
        request_data.status = image.id
        request_data.user_id = _user.id
        db_obj = image_db.create_one(db=db, obj_in=request_data)
        image_actives.openstack_import_image(
            opensdk,
            image,
            method='web-download',
            uri=request_data.image_soure_value
        )
        db_obj = image_db.update_one(db=db, db_obj=db_obj, obj_in={'status': 'importing'})
        background_thread = run_in_background(wait_image_import, args=(opensdk, image, db, db_obj,))
    else:
        image = image_actives.create_image_local(opensdk, filename=request_data.file_path, **image_params)
        request_data.create_time = int(time.time())
        request_data.update_time = int(time.time())
        request_data.image_uuid = image.id
        request_data.status = image.id
        request_data.user_id = _user.id
        db_obj = image_db.create_one(db=db, obj_in=request_data)
        background_thread = run_in_background(wait_image_import, args=(opensdk, image, db, db_obj,))
    return respon_200(data='')


@image_router.post("/image/delete", dependencies=[Depends(check_permission(["vms:image:delete"]))], summary="镜像删除")
async def image_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _image = image_db.get_one(db=db, id=int(i))
        image_db.update_one(db=db, db_obj=_image, obj_in={'status': 'deleted'})
        if _image.image_uuid:
            image = opensdk.conn.image.delete_image(_image.image_uuid)
            if image is None:
                data = image_db.remove(db=db, id=int(i))
            # run_in_background(wait_image_status, args=(opensdk, _image.image_uuid, db, jsonable_encoder(_image), 'None', 'delete'))
        else:
            data = image_db.remove(db=db, id=int(i))
        opensdk.close()
    return respon_200(data='data')


@image_router.post("/image/info", dependencies=[Depends(check_permission(["vms:image:info"]))], summary="镜像详情")
async def image_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = image_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@image_router.post("/image/update", dependencies=[Depends(check_permission(["vms:image:update"]))], summary="镜像更新")
async def image_update(request_data: OpenstackImageUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    opensdk = get_openstacksdk(db)
    open_data = {}
    open_dict = jsonable_encoder(request_data)
    for i in open_dict:
        if i == "id":
            pass
        elif i == "hw_boot_menu":
            if open_dict.get(i):
                open_data[i] = 'true'
            else:
                open_data[i] = 'false'
        else:
            if open_dict.get(i):
                open_data[i] = open_dict.get(i)
    _image = image_db.get(db=db, id=request_data.id)
    image_actives.openstack_update_image(opensdk, _image.image_uuid, **open_data)
    data = image_db.update_one(db=db, db_obj=_image, obj_in=request_data)
    opensdk.close()
    return respon_200(data=data, msg='修改成功')


@image_router.post('/image/file/upload', summary="镜像文件上传")
async def file_upload_image(title: str = Form(None), file: UploadFile = Form(...)):
    _uuid = uuid.uuid1().hex
    cont = await file.read()
    with open(os.path.join('/tmp', _uuid + '.img'), 'wb') as f:
        f.write(cont)
    return respon_2000(data={'file_path': os.path.join('/tmp', _uuid + '.img')})
