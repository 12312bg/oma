#
from fastapi.encoders import jsonable_encoder

from ..openstakapis import get_openstacksdk
from ..crud import instance_db, volume_db, snapshots_db
from ..active.volume import volume_actives
from ..active.active_wait import wait_volume_status
from utils.tools import run_in_background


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
