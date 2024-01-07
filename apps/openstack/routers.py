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
from .views.instance import instance_router
from .views.flavor import flavor_router
from .views.hosts import host_router
from .views.images import image_router
from .views.networks import net_router
from .views.volumes import volume_router
from .views.snapshots import snapshot_router
from .views.clouds import resource_router
from .views.safe import safe_router
from .views.auth3 import auth_router

openstack_routers = APIRouter()
openstack_routers.include_router(instance_router)
openstack_routers.include_router(image_router)
openstack_routers.include_router(volume_router)
openstack_routers.include_router(snapshot_router)
openstack_routers.include_router(net_router)
openstack_routers.include_router(flavor_router)
openstack_routers.include_router(host_router)
openstack_routers.include_router(resource_router)
openstack_routers.include_router(safe_router)
openstack_routers.include_router(auth_router)
