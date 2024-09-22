# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/22 17:12
@Function: 
@version :  1.0
@Desc    :  None
"""
import time
from ..devices.openstack.services import openstack_volume_service
from ..cruds.cloud import cloud_db
from ..cruds.instance import volume_db, instance_db


class CloudVolumeService:
    @staticmethod
    def create(request_data, db, user, request):
        cloud_obj = cloud_db.get(db=db, id=request_data.cloud_id)
        volume = openstack_volume_service.create(cloud_obj, request_data, db, user)

    @staticmethod
    def delete(request_data, db, user, request):
        openstack_volume_service.delete(db, request_data)

    @staticmethod
    def attachment(request_data, db, user, request):
        _volume = volume_db.get_filter(db=db, filters={"volume_uuid": request.volume_uuid})
        cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
        openstack_volume_service.attachment(cloud_obj, db, _volume.volume_uuid, request_data.instance_uuid)

    @staticmethod
    def detach(request_data, db, user, request):
        _volume = volume_db.get_filter(db=db, filters={"volume_uuid": request.volume_uuid})
        cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
        volume_db.get_filter(db=db, filters={"volume_uuid": _volume.volume_uuid})
        _volume = volume_db.update_one(db=db, obj_in={'status': 'detaching'}, db_obj=_volume)
        openstack_volume_service.detach(cloud_obj, db, _volume, request_data)

    @staticmethod
    def resize(request_data, db, user, request):
        _volume = volume_db.get_filter(db=db, filters={"volume_uuid": request.volume_uuid})
        cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
        openstack_volume_service.resize(cloud_obj, db, _volume, request_data)

    @staticmethod
    def snapshot_add(request_data, db, user, request):
        _volume = volume_db.get_filter(db=db, filters={"volume_uuid": request.volume_uuid})
        cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
        openstack_volume_service.snapshot_add(cloud_obj, db, _volume, request_data)

    @staticmethod
    def update(request_data, db, user, request):
        _volume = volume_db.get(db=db, id=request_data.id)
        cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
        openstack_volume_service.update(cloud_obj, db, _volume, request_data)


cloud_volume_service = CloudVolumeService()
