from datetime import datetime
from utils.custom_exception import exception_pass
from .data_format import OpenstackFormats
from utils.loggers import logger


@exception_pass
def volume_sync(i, db, opensdk=None, update=False, volume_db=None, cloud=None):
    if isinstance(cloud, int):
        cloud_id = cloud
    else:
        cloud_id = cloud.id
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
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        elif k == "device_name":
            if eval(f'i.{v}'):
                new_data[k] = eval(f'i.{v}')[0]['device']
            else:
                new_data[k] = ""
        else:
            new_data[k] = eval(f'i.{v}')
    _volume = volume_db.get_filter(db=db, filters={'volume_uuid': i.id})
    if _volume:
        new_data['cloud_id'] = cloud_id
        volume_db.update_one(db=db, db_obj=_volume, obj_in=new_data)
        logger.info('卷更新成功!!')
    else:
        if not update:
            new_data['cloud_id'] = cloud_id
            new_data['user_id'] = 1
            volume_db.create_one(db=db, obj_in=new_data)
            logger.info('卷更创建成功!!')
