from fastapi import HTTPException
from datetime import datetime
from apps.openstack.crud import instance_db, image_db, volume_db, flavor_db, net_db, network_nat_db, subnet_db, network_port_db
from db.database import get_dbs
from apps.openstack.data_format import OpenstackFormats
from utils.exception import ExceptionStatus
from utils.loggers import logger

db = get_dbs()


def exception_handler(func):
    def wrapper(*args, **kwargs):
        is_except = False
        msg = kwargs.get('msg', ExceptionStatus.CODE_4110_EXCE['msg'])
        if not kwargs.get('is_except') is None:
            is_except = kwargs.pop('is_except')
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=msg)
            else:
                return e

    return wrapper


class OpenstackRsync:
    """openstack ==>同步数据到mysql数据"""
    @staticmethod
    @exception_handler
    def sync_vloume(**kwargs):
        openstack_volume = kwargs.get('volume')
        new_data = {}
        _fileds = OpenstackFormats.volume['fileds']
        for k, v in _fileds.items():
            if k == "size":
                new_data[k] = int(eval(f'openstack_volume.{v}'))
            elif k == "instance_uuid":
                if eval(f'openstack_volume.{v}'):
                    new_data[k] = eval(f'openstack_volume.{v}')[0]['server_id']
                else:
                    new_data[k] = ""
            elif k == "create_time":
                dt_obj = datetime.strptime(eval(f'openstack_volume.{v}').split('.')[0], "%Y-%m-%dT%H:%M:%S")
                new_data[k] = int(dt_obj.timestamp())
            elif k == "device_name":
                if eval(f'openstack_volume.{v}'):
                    new_data[k] = eval(f'openstack_volume.{v}')[0]['device']
                else:
                    new_data[k] = ""
            elif k == "user_id":
                new_data[k] = OpenstackFormats.volume['default'][k]
            else:
                new_data[k] = eval(f'openstack_volume.{v}')
        _volume = volume_db.get_filter(db=db, filters={'volume_uuid': openstack_volume.id})
        if _volume:
            volume_db.update_one(db=db, db_obj=_volume, obj_in=new_data)
        else:
            volume_db.create_one(db=db, obj_in=new_data)
        return _volume
