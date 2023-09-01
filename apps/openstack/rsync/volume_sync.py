from datetime import datetime
from apps.openstack.crud import volume_db
from apps.openstack.rsync.data_format import OpenstackFormats
from apps.openstack.active import exception_pass
from . import get_dbs
from apps.openstack.openstakapis import get_openstacksdk
from utils.loggers import logger


@exception_pass
def volume_sync(i, db=get_dbs(), opensdk=None, update=False):
    opensdk = get_openstacksdk(db)
    if isinstance(i, str):
        i = opensdk.conn.volume.find_volume(i, all_projects=True)
    new_data = {}
    _fileds = OpenstackFormats.volume['fileds']
    for k, v in _fileds.items():
        if k == "size":
            new_data[k] = int(eval(f'i.{v}'))
        elif k == "instance_uuid":
            if eval(f'i.{v}'):
                new_data[k] = eval(f'i.{v}')[0]['server_id']
            else:
                new_data[k] = ""
        elif k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}').split('.')[0], "%Y-%m-%dT%H:%M:%S")
            new_data[k] = int(dt_obj.timestamp())
        elif k == "device_name":
            if eval(f'i.{v}'):
                new_data[k] = eval(f'i.{v}')[0]['device']
            else:
                new_data[k] = ""
        elif k == "user_id":
            new_data[k] = OpenstackFormats.volume['default'][k]
        else:
            new_data[k] = eval(f'i.{v}')
    _volume = volume_db.get_filter(db=db, filters={'volume_uuid': i.id})
    if _volume:
        volume_db.update_one(db=db, db_obj=_volume, obj_in=new_data)
    else:
        if not update:
            volume_db.create_one(db=db, obj_in=new_data)
    db.flush()
    db.close()
    logger.info('卷更新成功!!')
