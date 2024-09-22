import uuid
from apps.cloud.cruds.instance import flavor_db, instance_db, volume_db
from apps.cloud.cruds.cloud import cloud_resource_db
from fastapi import HTTPException
from ..openstakapis import get_openstacksdk
from ..active.flavor import flavor_actives


def check_flavor(cloud_obj, flavor_data, db, user=1, cloud_flavor_uuid=None):
    flavor_uuid = uuid.uuid1()
    open_add = False
    db_add = False
    opensdk = get_openstacksdk(cloud_obj=cloud_obj)
    _flavor = {"ram": flavor_data['ram'] * 1024, 'vcpus': flavor_data['vcpus'], 'disk': flavor_data['disk']}

    open_flavor = flavor_actives.openstack_list_flavor(opensdk, **_flavor)
    flavor_obj = flavor_db.get_filter(db=db, filters=_flavor)
    open_flavor = [i for i in open_flavor]
    if open_flavor:
        flavor_uuid = list(open_flavor)[0].id
    else:
        open_add = True
    if flavor_obj:
        flavor_uuid = flavor_obj.flavor_uuid
    else:
        db_add = True

    if open_add:
        name = uuid.uuid1().hex
        opensdk.conn.compute.create_flavor(
            id=flavor_uuid,
            name=name,
            ram=_flavor['ram'],
            vcpus=_flavor['vcpus'],
            disk=_flavor['disk']
        )
    if db_add:
        name = uuid.uuid1().hex
        _flavor['flavor_uuid'] = flavor_uuid
        _flavor['status'] = "ACTIVE"
        _flavor['name'] = name
        _flavor['user_id'] = user
        _flavor['ram'] = _flavor['ram']
        flavor_db.create_one(db=db, obj_in=_flavor)
    opensdk.close()
    return flavor_uuid


def check_resorce(db, _user, type=None):
    cpu = 0
    mem = 0
    volume_count = 0
    volume_size = 0
    ret = cloud_resource_db.get_filter(db=db, filters={'user_id': _user.id})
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
        if volume_size >= user_volume_number or volume_size >= user_volume:
            return False
    if type == "instance":
        if mem >= user_mem or cpu >= user_cpu or volume_size >= user_volume_number or volume_size >= user_volume:
            return False
    return True
