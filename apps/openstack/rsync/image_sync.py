from datetime import datetime
from apps.openstack.crud import image_db, flavor_db
from apps.openstack.rsync.data_format import OpenstackFormats
from apps.openstack.active import exception_pass
from utils.loggers import logger
from . import get_dbs


@exception_pass
def image_sync(i, db=get_dbs(), opensdk=None, update=False):
    _add = OpenstackFormats.images['fileds']
    if i.properties is None:
        i.properties = {}
    ii = i.to_dict()
    new_data = {}
    for k, v in _add.items():
        if k == "size":
            if eval(f'i.{v}'):
                new_data[k] = int(eval(f'i.{v}'))
        elif k in ["image_type"]:
            if i.properties.get(k):
                new_data[k] = i.properties.get(k)
            else:
                new_data[k] = "Image"
        elif k in ['hw_firmware_type', 'hw_cdrom_bus']:
            if i.properties.get(k):
                new_data[k] = i.properties.get(k)
            else:
                new_data[k] = None
        elif k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        else:
            if not hasattr(i, v) or ii.get(v) is None:
                new_data[k] = OpenstackFormats.images['default'].get(k)
            else:
                new_data[k] = ii.get(v)
    _image = image_db.get_filter(db=db, filters={'image_uuid': i.id})
    if _image:
        image = image_db.update_one(db=db, db_obj=_image, obj_in=new_data)
    else:
        if not update:
            image = image_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("镜像更新成功")

@exception_pass
def flavor_sync(i, db=get_dbs(), opensdk=None, update=False):
    _fileds = OpenstackFormats.flavor['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "ram":
            new_data[k] = int(eval(f'i.{v}') / 1024)
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.flavor['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _flavor = flavor_db.get_filter(db=db, filters={'flavor_uuid': i.id})
    if _flavor:
        del new_data['name']
        flavor_db.update_one(db=db, db_obj=_flavor, obj_in=new_data)
    else:
        if not update:
            flavor_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("配置更新成功!!")