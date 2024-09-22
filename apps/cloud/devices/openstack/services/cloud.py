# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/21 14:04
@Function: 
@version :  1.0
@Desc    :  None
"""
from apps.cloud.cruds.instance import instance_db, image_db, network_port_db, volume_db, host_db, flavor_db
from ..active.instance import instance_active
from ..active.image import image_actives
from ..active.flavor import flavor_actives
from ..active.network import network_active
from ..active.volume import volume_actives


def delete_all_openstack(db, opensdk, user_id):
    filters = {'user_id': user_id}
    user_instance = instance_db.get_data(db=db, filters=filters)
    user_flavor = flavor_db.get_data(db=db, filters=filters)
    user_image = image_db.get_data(db=db, filters=filters)
    user_volumes = volume_db.get_data(db=db, filters=filters)
    for i in user_instance:
        instance_active.instance_delete(opensdk, {'instance_uuid': i.instance_uuid})
        instance_db.remove(db=db, id=i.id)
    for i in user_flavor:
        flavor_actives.openstack_delete_flavor(opensdk, i.flavor_uuid)
        flavor_db.remove(db=db, id=i.id)
    for v in user_volumes:
        volume_actives.delete(opensdk, v.volume_uuid)
        volume_db.remove(db=db, id=v.id)
    for image in user_image:
        image_actives.delete(opensdk, image.image_uuid)
        image_db.remove(db=db, id=image.id)
    opensdk.close()
    return ''
