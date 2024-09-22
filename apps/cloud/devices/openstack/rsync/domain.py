from datetime import datetime
import time
import uuid
from utils.custom_exception import exception_pass
from .data_format import OpenstackFormats
from utils.loggers import logger
from ..active.zone import domain_action


@exception_pass
def zone_sync(i, db, opensdk=None, update=False, zone_db=None, cloud=None):
    if isinstance(cloud, int):
        cloud_id = cloud
    else:
        cloud_id = cloud.id
    new_data = {}
    _fileds = OpenstackFormats.zone['filed']
    for k, v in _fileds.items():
        if k == 'is_active':
            new_data[k] = i.state['available']
        else:
            new_data[k] = eval(f'i.{v}')
    _zone = zone_db.get_filter(db=db, filters={'name': i.name, 'cloud_id': cloud_id})
    if _zone:
        new_data['cloud_id'] = cloud_id
        zone_db.update_one(db=db, db_obj=_zone, obj_in=new_data)
        logger.info('可用域更新成功!!')
    else:
        if not update:
            new_data['cloud_id'] = cloud_id
            new_data['user_id'] = 1
            new_data['create_time'] = int(time.time())
            new_data['status'] = 'active'
            zone_db.create_one(db=db, obj_in=new_data)
            logger.info('可用域创建成功!!')


@exception_pass
def project_sync(i, db, opensdk=None, update=False, project_db=None, cloud=None):
    if isinstance(cloud, int):
        cloud_id = cloud
    else:
        cloud_id = cloud.id
    new_data = {}
    _fileds = OpenstackFormats.project['filed']
    for k, v in _fileds.items():
        new_data[k] = eval(f'i.{v}')
    _project = project_db.get_filter(db=db, filters={'name': i.name})
    if _project:
        # new_data['cloud_id'] = cloud_id
        # project_db.update_one(db=db, db_obj=_project, obj_in=new_data)
        # logger.info('项目更新成功!!')
        pass
    else:
        if not update:
            # new_data['cloud_id'] = cloud_id
            # new_data['user_id'] = 1
            new_data['create_time'] = int(time.time())
            new_data['status'] = 'active'
            project_db.create_one(db=db, obj_in=new_data)
            logger.info('项目创建成功!!')


@exception_pass
def domain_sync(i, db, opensdk=None, update=False, domain_db=None, cloud=None):
    if isinstance(cloud, int):
        cloud_id = cloud
    else:
        cloud_id = cloud.id
    new_data = {}
    _fileds = OpenstackFormats.domain['filed']
    for k, v in _fileds.items():
        new_data[k] = eval(f'i.{v}')
    _project = domain_db.get_filter(db=db, filters={'name': i.name})
    if _project:
        # new_data['cloud_id'] = cloud_id
        # domain_db.update_one(db=db, db_obj=_project, obj_in=new_data)
        # logger.info('域更新成功!!')
        pass
    else:
        if not update:
            # new_data['cloud_id'] = cloud_id
            # new_data['user_id'] = 1
            new_data['create_time'] = int(time.time())
            new_data['status'] = 'active'
            domain_db.create_one(db=db, obj_in=new_data)
            logger.info('域创建成功!!')
