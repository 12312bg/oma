from datetime import datetime
from utils.custom_exception import exception_pass
from utils.loggers import logger

from apps.cloud.cruds.instance import snapshots_db
from apps.cloud.devices.openstack.active.snapshot import snapshot_active

from .data_format import OpenstackFormats


@exception_pass
def snapshot_sync(i, db, opensdk=None, update=False, user_id=1, cloud=None):
    if isinstance(i, str):
        i = snapshot_active.find_snapshot(opensdk, i)
    new_data = {}
    _filed = OpenstackFormats.snapshot['filed']
    for k, v in _filed.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}').split('.')[0], "%Y-%m-%dT%H:%M:%S")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        else:
            new_data[k] = eval(f'i.{v}')
    _snapshot = snapshots_db.get_filter(db=db, filters={'snapshot_uuid': i.id})
    if _snapshot:
        new_data['cloud_id'] = cloud.id
        snapshots_db.update_one(db=db, db_obj=_snapshot, obj_in=new_data)
        logger.info('卷快照更新成功!!')
    else:
        if not update:
            new_data['cloud_id'] = cloud.id
            new_data['user_id'] = user_id
            snapshots_db.create_one(db=db, obj_in=new_data)
            logger.info('卷快照更创建成功!!')
