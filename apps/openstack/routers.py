#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routers.py
@Time    :   2023/06/12 16:02:06
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''

from fastapi import APIRouter
from .views import instance_router, image_router, volume_router, net_router, flavor_router, host_router, resource_router, safe_router

openstack_routers = APIRouter()
openstack_routers.include_router(instance_router)
openstack_routers.include_router(image_router)
openstack_routers.include_router(volume_router)
openstack_routers.include_router(net_router)
openstack_routers.include_router(flavor_router)
openstack_routers.include_router(host_router)
openstack_routers.include_router(resource_router)
openstack_routers.include_router(safe_router)
