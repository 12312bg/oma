# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/3/4 12:06
@Function: 
@version :  1.0
@Desc    :  None
"""

from .. import users_db
from ..cruds.cloud import cloud_db, cloud_type_db
from ..cruds.instance import instance_db, image_db, host_db, network_port_db
import json


def get_username(user_id, db, username='-'):
    username = username
    user_obj = users_db.get_one(db=db, id=int(user_id))
    if user_obj:
        username = user_obj.user_name
    return username


def get_cloud(cloud_id, db, cloud_icon='-', cloud_name='-', cloud_type='-'):
    if cloud_id:
        cloud_obj = cloud_db.get_one(db=db, id=int(cloud_id))
        if cloud_obj:
            cloud_name = cloud_obj.cloud_name

            if cloud_obj.cloud_type:
                cloud_type = cloud_obj.cloud_type.type
                cloud_icon = cloud_obj.cloud_type.icon
    return {'cloud_name': cloud_name, 'cloud_icon': cloud_icon, 'cloud_type': cloud_type}


def get_instance(instance_id, db, instance_name='-', instance_ip='-'):
    instance_obj = instance_db.get_filter(db, filters={'instance_uuid': instance_id})
    if instance_obj:
        instance_name = instance_obj.name
        if instance_obj.instance_ip:
            instance_ip = json.loads(instance_obj.instance_ip)
    return {'instance_name': instance_name, "instance_ip": instance_ip}


def get_instance_filter(filters, db, is_count=False):
    if is_count:
        count = instance_db.get_count(db=db, filters=filters)
        return count
    else:
        data = instance_db.get_filter(db=db, filters=filters)
        return data


def get_image(image_uuid, db, image_name='-'):
    image_obj = image_db.get_filter(db, filters={'image_uuid': image_uuid})
    if image_obj:
        image_name = image_obj.name
    return {'image_name': image_name}


def get_host(host_uuid, db, host_name='-'):
    _host = host_db.get_filter(db=db, filters={'host_uuid': host_uuid})
    if _host:
        host_name = _host.name
    return {'host_name': host_name}


def get_port(instance_uuid, db):
    _prot = network_port_db.get_filter_all(db=db, filters={'device_id': instance_uuid})


def get_instance_ip(instance_row, instance_ip=[]):
    if instance_row.ipv4:
        instance_ip = json.loads(instance_row.ipv4)
    return {'instance_ip': instance_ip}
