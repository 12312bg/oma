# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  images.py
@time   :  2023/8/14  10:47
@version:  1.0
@Desc   :  None
"""
import time
from fastapi.encoders import jsonable_encoder
from apps.common.depends import insert_log
from utils.tools import run_in_background
from apps.cloud.cruds.instance import image_db

from ..openstakapis import get_openstacksdk
from ..active.image import image_actives
from .active_wait import wait_image_import


class OpenstackImage:
    @staticmethod
    def create(cloud, request_data, _user, db):
        opensdk = get_openstacksdk(cloud)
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
        opensdk.close()

    @staticmethod
    def delete(cloud, _image):
        opensdk = get_openstacksdk(cloud)
        image = opensdk.conn.image.delete_image(_image.image_uuid)
        opensdk.close()

    @staticmethod
    def update(cloud, request_data, _image):
        opensdk = get_openstacksdk(cloud)
        open_data = {}
        update_data = jsonable_encoder(request_data)
        for i in update_data:
            if i in ["id"]:
                pass
            elif i == "hw_boot_menu":
                if update_data.get(i):
                    open_data[i] = 'true'
                else:
                    open_data[i] = 'false'
            else:
                if update_data.get(i):
                    open_data[i] = update_data.get(i)
        image_actives.openstack_update_image(opensdk, _image.image_uuid, **open_data)
        opensdk.close()


openstack_image_service = OpenstackImage()
