# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/22 14:26
@Function: 
@version :  1.0
@Desc    :  None
"""
import uuid
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from utils.exception import ExceptionStatus
from apps.common.depends import insert_log
from apps.cloud.devices.openstack.services import openstack_flavor_service
from ..cruds.instance import flavor_db
from ..cruds.cloud import cloud_db


class CloudFlavorServices:
    @staticmethod
    def create(request_data, db, user, request):
        pass

    @staticmethod
    def delete(request_data, db, user, request):
        for i in request_data.ids:
            _flavor = flavor_db.get(db=db, id=int(i))
            data = flavor_db.remove(db=db, id=int(i))
            if _flavor.cloud_id:
                cloud_obj = cloud_db.get(db=db, id=_flavor.cloud_id)
                openstack_flavor_service.delete(cloud_obj, _flavor)


cloud_flavor_service = CloudFlavorServices()
