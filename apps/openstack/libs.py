import uuid
from .crud import flavor_db


def check_flavor(opensdk, flavor_data, db):
    existing_flavors = opensdk.conn.compute.flavors()
    flavor_uuid = ''
    for flavor in existing_flavors:
        if flavor.ram == flavor_data['ram'] and flavor.vcpus == flavor_data['vcpus'] and flavor.disk == flavor_data['disk']:
            flavor_uuid = flavor.id
    if not flavor_uuid:
        flavor_ram = flavor_data['ram']  # in MB
        flavor_vcpus = flavor_data['vcpus']
        flavor_disk = flavor_data['disk']  # in GB

        # Create the flavor
        flavor = opensdk.conn.compute.create_flavor(
            name=uuid.uuid1().hex,
            ram=flavor_ram,
            vcpus=flavor_vcpus,
            disk=flavor_disk
        )
        # Wait for the flavor to be successfully created
        opensdk.compute.wait_for_status(flavor, status='ACTIVE')
        flavor_uuid = flavor.id
        flavor_data['status'] = "ACTIVE"
        flavor_db.update_one(db=db, obj_in=flavor_data)
    return flavor_uuid
