# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/21 14:03
@Function: 
@version :  1.0
@Desc    :  None
"""
from .schemas import InstanceCreate, OpenstackAuth
from ..openstakapis import get_openstacksdk


class OpenstackInstance:
    @staticmethod
    def create(auth, query):
        # 校验
        v_data = InstanceCreate(**query)
        v_auth = OpenstackAuth(**auth)
        opensdk = get_openstacksdk(cloud=v_auth)
        _instance = opensdk.create_instance(**v_data.to_dict())
        return _instance

    @staticmethod
    def delete(auth, query):
        pass


openstack_instance = OpenstackInstance()