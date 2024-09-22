# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/22 16:12
@Function: 
@version :  1.0
@Desc    :  None
"""
import subprocess
from fastapi.encoders import jsonable_encoder
from apps.cloud.devices.openstack.services import openstack_image_service
from ..cruds.instance import image_db
from ..cruds.cloud import cloud_db


class CloudImageServices:
    @staticmethod
    def create(request_data, db, user, request):
        cloud_obj = cloud_db.get(db=db, id=request_data.cloud_id)
        openstack_image_service.create(cloud_obj, request_data, user, db)

    @staticmethod
    def delete(request_data, db, user, request):
        for i in request_data.ids:
            _image = image_db.get_one(db=db, id=int(i))
            cloud_obj = cloud_db.get(db=db, id=_image.cloud_id)
            if _image.is_protected:
                pass
            else:
                image_db.update_one(db=db, db_obj=_image, obj_in={'status': 'deleted'})
                openstack_image_service.delete(cloud_obj, _image)

    @staticmethod
    def update(request_data, db, user, request):
        _image = image_db.get(db=db, id=request_data.id)
        cloud_obj = cloud_db.get(db=db, id=_image.cloud_id)
        openstack_image_service.update(cloud_obj, request_data, _image)
        data = image_db.update_one(db=db, db_obj=_image, obj_in=request_data)

    @staticmethod
    def get_file_info(file):
        data = {'file_format': '', 'virtual_size': 0, 'disk_size': 0}
        shell_cmd = f"qemu-img info {file}"
        result = subprocess.run(shell_cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            lines = result.stdout.split('\n')
            for line in lines:
                if line.startswith('virtual size:'):
                    data['virtual_size'] = line.split(':')[1].strip().split()[0].strip()
                elif line.startswith('disk size:'):
                    data['disk_size'] = line.split(':')[1].strip()
                elif line.startswith('file format:'):
                    data['file_format'] = line.split(':')[1].strip()
        return data


cloud_image_service = CloudImageServices()
