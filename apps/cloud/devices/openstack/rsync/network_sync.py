import json
from datetime import datetime
from utils.custom_exception import exception_pass
from utils.loggers import logger
from .data_format import OpenstackFormats


@exception_pass
def network_sync(i, db, opensdk=None, update=False, network_db=None, cloud=None):
    _fileds = OpenstackFormats.network['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            if hasattr(i, 'created_at'):
                k = v = 'created_at'
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%S")
            else:
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.flavor['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = network_db.get_filter(db=db, filters={'net_uuid': i.id})
    if _net:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        network_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud.id
            network_db.create_one(db=db, obj_in=new_data)
    logger.info("网络更新成功!!!")


@exception_pass
def subnet_sync(i, db, opensdk=None, update=False, network_db=None, subnet_db=None, cloud=None):
    _fileds = OpenstackFormats.sub_net['fileds']
    _net = network_db.get_filter(db=db, filters={'net_uuid': i.network_id})
    new_data = {'net_id': _net.id}
    for k, v in _fileds.items():
        if k == "create_time":
            if hasattr(i, 'created_at'):
                k = v = 'created_at'
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%S")
            else:
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        elif k == "dns_nameservers":
            dns = eval(f'i.{v}')
            new_data[k] = "\n".join(dns)
        elif k == "allocation_pools":
            pool = [item['start'] + ',' + item['end'] for item in eval(f'i.{v}')]
            new_data[k] = "\n".join(pool)
        elif k == "is_gateway_enabled":
            if i.gateway_ip:
                new_data[k] = True
            else:
                new_data[k] = False
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.flavor['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = subnet_db.get_filter(db=db, filters={'subnet_uuid': i.id})
    if _net:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        subnet_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            new_data['cloud_id'] = cloud.id
            subnet_db.create_one(db=db, obj_in=new_data)
    logger.info("子网更新成功!!!")


@exception_pass
def netport_sync(i, db, opensdk=None, update=False, network_port_db=None, cloud=None):
    _fileds = OpenstackFormats.net_port['fileds']
    if i.fixed_ips:
        subnet_uuid = i.fixed_ips[0]['subnet_id']
        ip = i.fixed_ips[0]['ip_address']
    else:
        subnet_uuid = ''
        ip = ''
    new_data = {'ip': ip, 'subnet_uuid': subnet_uuid}
    for k, v in _fileds.items():
        if k == "create_time":
            if hasattr(i, 'created_at'):
                v = "created_at"
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%S")
            else:
                dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        elif k == "allowed_address_pairs":
            new_data[k] = json.dumps(eval(f'i.{v}'))
        elif k == "fixed_ips":
            if eval(f'i.{v}'):
                new_data[k] = json.dumps(eval(f'i.{v}'))
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.net_port['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = network_port_db.get_filter(db=db, filters={'port_uuid': i.id})
    if _net:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        network_port_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            new_data['cloud_id'] = cloud.id
            port = network_port_db.create_one(db=db, obj_in=new_data)
    logger.info("网络端口更新成功!!!")


@exception_pass
def group_sync(i, db, opensdk=None, update=False, safe_group_db=None, cloud=None):
    _fileds = OpenstackFormats.net_group['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.net_group['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = safe_group_db.get_filter(db=db, filters={'group_uuid': i.id})
    if _net:
        del new_data['name']
        new_data['cloud_id'] = cloud.id
        safe_group_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud.id
            safe_group_db.create_one(db=db, obj_in=new_data)
    logger.info("网络安全组更新成功!!!")


@exception_pass
def group_rule_sync(i, db, opensdk=None, update=False, safe_group_rule_db=None, cloud=None):
    _fileds = OpenstackFormats.net_group_rule['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.net_group_rule['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _rule = safe_group_rule_db.get_filter(db=db, filters={'rule_uuid': i.id})

    if _rule:
        new_data['cloud_id'] = cloud.id
        safe_group_rule_db.update_one(db=db, db_obj=_rule, obj_in=new_data)
    else:
        if not update:
            new_data['cloud_id'] = cloud.id
            safe_group_rule_db.create_one(db=db, obj_in=new_data)
    logger.info("安全组规则更新成功!!!")
