#
import time
from fastapi.encoders import jsonable_encoder

from ..openstakapis import get_openstacksdk
from ..crud import instance_db, volume_db, snapshots_db, image_db
from ..active.volume import volume_actives
from ..active.snapshot import snapshot_active
from ..active.instance import instance_active
from ..active.active_wait import wait_volume_status
from utils.tools import run_in_background
from ..rsync.snapshots import snapshot_sync


def delete_volume(db, request_data, cloud=None):
    """删除卷"""
    data = {"data": '', "code": 2000, "msg": ''}
    opensdk = get_openstacksdk(db)
    for i in request_data.ids:
        _vol = volume_db.get(db=db, id=int(i))
        if volume_actives.get_one(opensdk, _vol.volume_uuid) is None:
            volume_db.remove(db=db, id=int(i))
            continue
        if _vol.status == 'in-use':
            data['code'] = 4044
            data['msg'] = '卷正在使用中无法删除'
            continue
        if snapshots_db.get_filter(db=db, filters={'volume_uuid': _vol.volume_uuid}):
            data['code'] = 4041
            data['msg'] = '卷有快照无法删除'
            continue
        volume_db.update_one(db=db, db_obj=_vol, obj_in={'status': 'deleting'})
        if _vol.volume_uuid:
            o_vol = volume_actives.get_one(opensdk, _vol.volume_uuid)
            if o_vol:
                volume_db.remove(db=db, id=int(i))
                volume_actives.delete(opensdk, _vol.volume_uuid)
                run_in_background(wait_volume_status, args=(opensdk, _vol.volume_uuid, db, jsonable_encoder(_vol), 'deleted', 'delete'))
            else:
                volume_db.remove(db=db, id=int(i))
        else:
            volume_db.remove(db=db, id=int(i))
    opensdk.close()
    return data


def snapshot_add(db, instance, snapshot_name, user_id):
    opensdk = get_openstacksdk(db)
    image = instance_active.instance_snapshot_create(opensdk, instance_uuid=instance['instance_uuid'], snapshot_name=snapshot_name)
    if image is None:
        print(image)
    else:
        image_data = image.to_dict()
        c_data = {'name': snapshot_name, 'image_uuid': image_data.get('id'), 'image_type': 'snapshot', 'user_id': user_id,
                  'size': int(image.min_disk) * 1024 * 1024 * 1024, 'status': image_data.get('status'), 'hw_boot_menu': 1,
                  'image_soure': 'snapshot', 'visibility': 'private', 'disk_format': image_data.get('disk_format'), 'os_type': image_data.get('os_type'),
                  'os_distro': image_data.get('os_distro'), 'os_version': image_data.get('os_version')}
        image_db.create_one(db=db, obj_in=c_data)
    volume = volume_db.get_list(db=db, page=0, size=0, filters={'instance_uuid': instance.get('instance_uuid'), 'is_bootable': 1})
    time.sleep(5)
    snapshot_list = []
    snapshot_data = []
    for volume in volume['dataList']:
        print(volume.is_bootable)
        snapshot = snapshot_active.get_list(opensdk, volume_id=volume.volume_uuid)
        for ss in snapshot:
            snapshot_list.append(ss)
        for ii in volume.volume_snapshots:
            snapshot_data.append(ii.snapshot_uuid)
    for n in snapshot_list:
        if n.id not in snapshot_data:
            snapshot_sync(n, db, update=False, user_id=user_id)
    opensdk.close()


def image_add(db, instance, snapshot_name, user_id):
    opensdk = get_openstacksdk(db)
    image = instance_active.instance_snapshot_create(opensdk, instance_uuid=instance['instance_uuid'], snapshot_name=snapshot_name)
    if image is None:
        print(image)
    else:
        image_data = image.to_dict()
        c_data = {'name': snapshot_name, 'image_uuid': image_data.get('id'), 'image_type': 'snapshot', 'user_id': user_id,
                  'size': int(image.min_disk) * 1024 * 1024 * 1024, 'status': image_data.get('status'), 'hw_boot_menu': 1,
                  'image_soure': 'snapshot', 'visibility': 'private', 'disk_format': image_data.get('disk_format'), 'os_type': image_data.get('os_type'),
                  'os_distro': image_data.get('os_distro'), 'os_version': image_data.get('os_version')}
        image_db.create_one(db=db, obj_in=c_data)
    opensdk.close()
