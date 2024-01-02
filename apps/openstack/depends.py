import uuid
from apps.openstack.crud import flavor_db, resource_db, instance_db, volume_db
from utils.response import respon_200, respon_2000
from fastapi import HTTPException
from utils.exception import ExceptionStatus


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


def check_resorce(db, _user, type=None):
    cpu = 0
    mem = 0
    volume_count = 0
    volume_size = 0
    ret = resource_db.get_filter(db=db, filters={'user_id': _user.id})
    if not ret:
        raise HTTPException(status_code=4112, detail='资源不足,请联系管理员')
    user_mem = ret.mem
    user_cpu = ret.cpu
    user_volume_number = ret.volume_number
    user_volume = ret.volume
    if ret.mem is None:
        user_mem = 0
    if ret.cpu is None:
        user_cpu = 0
    if ret.volume_number is None:
        user_volume_number = 0
    if ret.volume is None:
        user_volume = 0

    for i in instance_db.get_data(db=db, filters={'user_id': _user.id}):
        for vlo in volume_db.get_data(db=db, filters={'instance_uuid': i.instance_uuid}):
            volume_count = volume_count + 1
            volume_size = volume_size + vlo.size
        cpu = cpu + i.vcpus
        mem = mem + i.ram
    if type == "volume":
        print(user_volume_number, user_volume, volume_size, volume_size)
        if volume_size >= user_volume_number or volume_size >= user_volume:
            return False
    elif type == "instance":
        if mem >= user_mem or cpu >= user_cpu or volume_size >= user_volume_number or volume_size >= user_volume:
            return False
    else:
        return True
