import json
from datetime import datetime

from utils.custom_exception import exception_pass
from utils.loggers import logger

from ..active.flavor import flavor_actives
from ..active.network import network_active
from ..active.instance import instance_active
from .data_format import OpenstackFormats


@exception_pass
def instance_sync(i, db, opensdk=None, update=False, instance_db=None, cloud=None):
    if isinstance(cloud, int):
        cloud_id = cloud
    else:
        cloud_id = cloud.id
    if isinstance(i, str):
        i = instance_active.get_one(i)
    comm = {'networks_names': [], 'networks_ids': [], 'ipv4': [], 'ipv6': [], "ips": []}
    for net in i.addresses:
        comm['networks_names'].append(net)
        _net = network_active.find_net(opensdk=opensdk, net_uuid=net)
        comm['networks_ids'].append(_net.id)
        for ipinfo in i.addresses[net]:
            comm['ips'].append(ipinfo.get('addr'))
            if ipinfo['version'] == 6:
                comm['ipv6'].append(
                    {'ip': ipinfo.get('addr'), 'mac': ipinfo.get('OS-EXT-IPS-MAC:mac_addr'), 'type': ipinfo.get('OS-EXT-IPS:type')})
            else:
                comm['ipv4'].append(
                    {'ip': ipinfo.get('addr'), 'mac': ipinfo.get('OS-EXT-IPS-MAC:mac_addr'), 'type': ipinfo.get('OS-EXT-IPS:type')})
    new_data = {}
    _add = OpenstackFormats.instance_data['add']
    for k, v in _add.items():
        if k == "networks_names":
            new_data['networks_names'] = json.dumps(comm.get('networks_names'))
            new_data['networks_ids'] = json.dumps(comm.get('networks_ids'))
        elif k == 'ipv4':
            new_data['ipv4'] = json.dumps([ip.get('ip') for ip in comm.get('ipv4')])
        elif k == 'ipv6':
            new_data['ipv6'] = json.dumps([ip.get('ip') for ip in comm.get('ipv6')])
        elif k == 'ipv4_mac':
            new_data['ipv4_mac'] = json.dumps([ip.get('mac') for ip in comm.get('ipv4')])
        elif k == 'ipv6_mac':
            new_data['ipv6_mac'] = json.dumps([ip.get('mac') for ip in comm.get('ipv6')])
        elif k == "flavor_uuid":
            _flavor = flavor_actives.flavor_find(opensdk, flavor_uuid=i.flavor.id)
            if _flavor:
                new_data[k] = _flavor.id
            else:
                new_data[k] = ''
        elif k == 'create_time':
            dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
            new_data[k] = int(dt_obj.timestamp()) + 8 * 60 * 60

        elif k == 'instance_ip':
            new_data[k] = json.dumps(comm.get('ips'))
        elif k == 'ram':
            new_data[k] = int(eval(f'i.{v}') / 1024)
        else:
            new_data[k] = eval(f'i.{v}')
    _instance = instance_db.get_filter(db=db, filters={'instance_uuid': i.id})
    if _instance:
        new_data['cloud_id'] = cloud_id
        instance_db.update_one(db=db, db_obj=_instance, obj_in=new_data)
        logger.info('实例更新同步完成!!!')
    else:
        if not update:
            new_data['user_id'] = 1
            new_data['cloud_id'] = cloud_id
            instance_db.create_one(db=db, obj_in=new_data)
            logger.info('实例创建同步完成!!!')
