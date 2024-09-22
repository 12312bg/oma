# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  host_sync.py
@time   :  2023/8/9  20:27
@version:  1.0
@Desc   :  None
"""

from datetime import datetime
from utils.custom_exception import exception_pass
from utils.loggers import logger
from .data_format import OpenstackFormats


@exception_pass
def host_sync(i, db, update=False, host_db=None, cloud=None):
    _add = OpenstackFormats.host['fileds']
    ii = i.to_dict()
    new_data = {}
    for k, v in _add.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        elif k == "zone_uuid":
            new_data[k] = eval(f'i.{v}')
        else:
            if not hasattr(i, v) or ii.get(v) is None:
                new_data[k] = OpenstackFormats.host['default'].get(k)
            else:
                new_data[k] = ii.get(v)
    _host = host_db.get_filter(db=db, filters={'host_ip': i.host_ip, 'host_uuid': i.id})
    if _host:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        host = host_db.update_one(db=db, db_obj=_host, obj_in=new_data)
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud.id
            host = host_db.create_one(db=db, obj_in=new_data)
    logger.info("host更新成功!!!")
