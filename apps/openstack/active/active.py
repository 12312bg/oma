from apps.openstack.crud import instance_db, image_db, network_port_db, volume_db, host_db, resource_db, flavor_db
from ..active.instance import instance_active
from ..active.image import image_actives
from ..active.flavor import flavor_actives
from ..active.network import network_active


def delete_all_openstack(db, opensdk, user_id):
    filters = {'user_id': user_id}
    user_instance = instance_db.get_data(db=db, filters=filters)
    user_flavor = flavor_db.get_data(db=db, filters=filters)
    user_image = image_db.get_data(db=db, filters=filters)
    for i in user_instance:
        instance_active.instance_delete({'instance_uuid':i.instance_uuid})
    return ''
