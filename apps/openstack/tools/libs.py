import uuid
from apps.openstack.crud import flavor_db, resource_db, instance_db, volume_db


def check_flavor(opensdk, flavor_data, db, user=1):
    _flavor = {"ram": flavor_data['ram'] * 1024, 'vcpus': flavor_data['vcpus'], 'disk': flavor_data['disk']}
    flavor_uuid = ''
    flavor_obj = flavor_db.get_filter(db=db, filters=_flavor)
    if flavor_obj:
        flavor_uuid = flavor_obj.flavor_uuid
    if not flavor_uuid:
        name = uuid.uuid1().hex
        # Create the flavor
        flavor = opensdk.conn.compute.create_flavor(
            name=name,
            ram=_flavor['ram'],
            vcpus=_flavor['vcpus'],
            disk=_flavor['disk']
        )
        # Wait for the flavor to be successfully created
        # opensdk.conn.compute.wait_for_status(flavor, status='ACTIVE')
        _flavor['flavor_uuid'] = flavor.id
        _flavor['status'] = "ACTIVE"
        _flavor['name'] = name
        _flavor['user_id'] = user
        _flavor['ram'] = _flavor['ram'] / 1024
        flavor_db.create_one(db=db, obj_in=_flavor)
        flavor_uuid = flavor.id
    return flavor_uuid