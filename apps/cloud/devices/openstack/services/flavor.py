# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/22 14:40
@Function: 
@version :  1.0
@Desc    :  None
"""
from fastapi.encoders import jsonable_encoder
from apps.common.depends import insert_log
from ..openstakapis import get_openstacksdk
from ..active.flavor import flavor_actives


class OpenstackFlavorServices:
    @staticmethod
    def create(cloud, flavor_data):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        flavor = flavor_actives.openstack_add_flavor(opensdk, **flavor_data)
        opensdk.close()

    @staticmethod
    def delete(cloud, _flavor):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        flavor_actives.openstack_delete_flavor(opensdk, _flavor.flavor_uuid, is_except=False)
        opensdk.close()


openstack_flavor_service = OpenstackFlavorServices()
