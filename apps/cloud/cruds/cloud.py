# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  instance.py
@time   :  2023/6/29  21:37
@version:  1.0
@Desc   :  None
"""
from db.base import CRUDBase
from ..models.cloud import Cloud, CloudType, CloudResources
from ..models.region import CloudZone
from ..schemas.cloud import CloudCreate, CloudTypeCreate, CloudUpdate, CloudTypeUpdate, CloudResourcesCreate, CloudResourcesUpdate


class CRUDCloud(CRUDBase[Cloud, CloudCreate, CloudUpdate]):
    pass


class CRUDCloudType(CRUDBase[CloudType, CloudTypeCreate, CloudTypeUpdate]):
    pass


class CRUDCloudResources(CRUDBase[CloudResources, CloudResourcesCreate, CloudResourcesUpdate]):
    pass


class CRUDCloudZone(CRUDBase[CloudZone, CloudResourcesCreate, CloudResourcesUpdate]):
    pass


cloud_db = CRUDCloud(Cloud)
cloud_type_db = CRUDCloudType(CloudType)
cloud_resource_db = CRUDCloudResources(CloudResources)
cloud_log_db = CRUDCloud(Cloud)
cloud_zone_db = CRUDCloudZone(CloudZone)
