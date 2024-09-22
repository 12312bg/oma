from datetime import datetime
from utils.custom_exception import exception_pass
from utils.loggers import logger
from .data_format import OpenstackFormats


@exception_pass
def image_sync(i, db, opensdk=None, update=False, image_db=None,cloud=None):
    _add = OpenstackFormats.images['fileds']
    if i.properties is None:
        i.properties = {}
    ii = i.to_dict()
    if ii['size'] == 0 and i['status'] == 'active':
        ii['size'] = int(ii.get('min_disk'))
    else:
        ii['size'] = int(ii.get('size'))
    new_data = {}
    for k, v in _add.items():
        if k in ['hw_firmware_type', 'hw_cdrom_bus']:
            if i.properties.get(k):
                new_data[k] = i.properties.get(k)
            else:
                new_data[k] = None
        elif k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        elif k == 'image_type':
            if i.properties.get(v) is None:
                new_data[k] = 'Image'
            else:
                new_data[k] = 'snapshot'
        else:
            if not hasattr(i, v) or ii.get(v) is None:
                new_data[k] = OpenstackFormats.images['default'].get(k)
            else:
                new_data[k] = ii.get(v)
    _image = image_db.get_filter(db=db, filters={'image_uuid': i.id})
    if _image:
        new_data['cloud_id'] = cloud.id
        print(new_data)
        image = image_db.update_one(db=db, db_obj=_image, obj_in=new_data)
        logger.info("镜像更新成功")
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud.id
            image = image_db.create_one(db=db, obj_in=new_data)
            logger.info("镜像创建成功")


@exception_pass
def flavor_sync(i, db, opensdk=None, update=False, flavor_db=None,cloud=None):
    _fileds = OpenstackFormats.flavor['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "ram":
            new_data[k] = int(eval(f'i.{v}'))
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.flavor['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _flavor = flavor_db.get_filter(db=db, filters={'flavor_uuid': i.id})

    if _flavor:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        flavor_db.update_one(db=db, db_obj=_flavor, obj_in=new_data)
        logger.info("flavor更新成功!!")
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud.id
            flavor_db.create_one(db=db, obj_in=new_data)
            logger.info("flavor创建成功!!")
