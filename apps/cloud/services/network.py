# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/26 16:30
@Function: 
@version :  1.0
@Desc    :  None
"""
from fastapi.encoders import jsonable_encoder
from ..devices.openstack.services import openstack_network


class CloudNetworkService:
    @staticmethod
    def create(cloud, request_data, user, db):
        openstack_network.create(cloud, request_data, user, db)


cloud_network_service = CloudNetworkService()
