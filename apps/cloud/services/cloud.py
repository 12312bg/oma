# -*- coding: utf-8 -*-
# @Author  : llq
# @Time    : 2024/2/21 11:37
# @Function:
from apps.cloud.devices.openstack import allsync
from ..cruds.cloud import cloud_db
import time


def cloud_rsync(db, cloud):
    allsync(db, cloud)
    cloud = cloud_db.get(db=db, id=cloud.id)
    cloud_db.update_one(db=db, db_obj=cloud, obj_in={'status': 'active'})
