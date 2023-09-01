import json
from datetime import datetime

from apps.openstack.crud import net_db, network_port_db, subnet_db, safe_group_db, safe_group_rule_db
from apps.openstack.rsync.data_format import OpenstackFormats
from apps.openstack.active import exception_pass
from utils.loggers import logger
from . import get_dbs


@exception_pass
def network_sync(i, db=get_dbs(), opensdk=None, update=False):
    _fileds = OpenstackFormats.network['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.flavor['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = net_db.get_filter(db=db, filters={'net_uuid': i.id})
    if _net:
        del new_data['name']
        net_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            net_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("网络更新成功!!!")


@exception_pass
def subnet_sync(i, db=get_dbs(), opensdk=None, update=False):
    _fileds = OpenstackFormats.sub_net['fileds']
    _net = net_db.get_filter(db=db, filters={'net_uuid': i.network_id})
    new_data = {'net_id': _net.id}
    for k, v in _fileds.items():
        if k == "create_time":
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
        subnet_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            subnet_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("子网更新成功!!!")


@exception_pass
def netport_sync(i, db=get_dbs(), opensdk=None, update=False):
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
        network_port_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            port = network_port_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("网络端口更新成功!!!")


@exception_pass
def group_sync(i, db=get_dbs(), opensdk=None, update=False):
    _fileds = OpenstackFormats.net_group['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.net_group['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _net = safe_group_db.get_filter(db=db, filters={'group_uuid': i.id})
    if _net:
        del new_data['name']
        safe_group_db.update_one(db=db, db_obj=_net, obj_in=new_data)
    else:
        if not update:
            safe_group_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("网络安全组更新成功!!!")


@exception_pass
def group_rule_sync(i, db=get_dbs(), opensdk=None, update=False):
    _fileds = OpenstackFormats.net_group_rule['fileds']
    new_data = {}
    for k, v in _fileds.items():
        if k == "create_time":
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp())
        else:
            if not hasattr(i, v):
                new_data[k] = OpenstackFormats.net_group_rule['default'][k]
            else:
                new_data[k] = eval(f'i.{v}')
    _rule = safe_group_rule_db.get_filter(db=db, filters={'rule_uuid': i.id})

    if _rule:
        safe_group_rule_db.update_one(db=db, db_obj=_rule, obj_in=new_data)
    else:
        if not update:
            safe_group_rule_db.create_one(db=db, obj_in=new_data)
    db.close()
    logger.info("安全组规则更新成功!!!")
