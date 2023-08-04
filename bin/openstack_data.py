# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  openstack.py
@time   :  2023/7/25  18:11
@version:  1.0
@Desc   :  None
"""
import argparse
import sys, json, sys, readline
from datetime import datetime
from apps.openstack.crud import instance_db, image_db, volume_db, flavor_db, net_db, network_nat_db, subnet_db, network_port_db
from db.database import get_dbs
from apps.openstack.openstack_active import OpenstackActive
from apps.openstack.data_format import OpenstackFormats
from apps.openstack.models import OpenstackInstance
from sqlalchemy import inspect
from utils.custom_log import my_logger

db = get_dbs()


def get_instance():
    db = get_dbs()
    try:
        instance = OpenstackActive.openstack_list_instance()
        for i in instance:
            comm = {'networks_names': [], 'ipv4': [], 'ipv6': []}
            for net in i.addresses:
                comm['networks_names'].append(net)
                for ipinfo in i.addresses[net]:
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
                elif k == 'ipv4':
                    new_data['ipv4'] = json.dumps([ip.get('ip') for ip in comm.get('ipv4')])
                elif k == 'ipv6':
                    new_data['ipv6'] = json.dumps([ip.get('ip') for ip in comm.get('ipv6')])
                elif k == 'ipv4_mac':
                    new_data['ipv4_mac'] = json.dumps([ip.get('mac') for ip in comm.get('ipv4')])
                elif k == 'ipv6_mac':
                    new_data['ipv6_mac'] = json.dumps([ip.get('mac') for ip in comm.get('ipv6')])
                elif k == 'user_id':
                    new_data[k] = OpenstackFormats.instance_data['default'][k]
                elif k == 'create_time':
                    dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
                    new_data[k] = int(dt_obj.timestamp())
                elif k == 'ram':
                    new_data[k] = int(eval(f'i.{v}') / 1024)
                else:
                    new_data[k] = eval(f'i.{v}')
            _instance = instance_db.get_filter(db=db, filters={'instance_uuid': i.id})
            if _instance:
                try:
                    instance_db.update_one(db=db, db_obj=_instance, obj_in=new_data)
                    print('===')
                except Exception as e:
                    print(e)
            else:
                try:
                    instance_db.create_one(db=db, obj_in=new_data)
                except Exception as e:
                    print(e)
    except Exception as e:
        print(e)


def get_images():
    images = OpenstackActive.openstack_list_image()
    _add = OpenstackFormats.images['fileds']
    for i in images:
        if i.properties is None:
            i.properties = {}
        ii = i.to_dict()
        try:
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
                elif k == "user_id":
                    new_data[k] = OpenstackFormats.images['default'][k]
                else:
                    new_data[k] = ii.get(v)
            _image = image_db.get_filter(db=db, filters={'image_uuid': i.id})
            if _image:
                image_db.update_one(db=db, db_obj=_image, obj_in=new_data)
            else:
                image_db.create_one(db=db, obj_in=new_data)
        except Exception as e:
            my_logger.error(e)
            print('===', e)


def get_volumes():
    try:
        volumes = OpenstackActive.openstack_list_volume()
        _fileds = OpenstackFormats.volume['fileds']
        for i in volumes:
            new_data = {}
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
                volume_db.create_one(db=db, obj_in=new_data)
    except Exception as e:
        print(e)


def get_flavor():
    try:
        flavor = OpenstackActive.openstack_list_flavor()
        _fileds = OpenstackFormats.flavor['fileds']
        for i in flavor:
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
                flavor_db.create_one(db=db, obj_in=new_data)
    except Exception as e:
        print(e)


def get_net():
    try:
        networks = OpenstackActive.openstack_list_net()
        _fileds = OpenstackFormats.network['fileds']
        for i in networks:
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
                net_db.create_one(db=db, obj_in=new_data)
    except Exception as e:
        print(e)


def get_subnet():
    try:
        subnetworks = OpenstackActive.openstack_list_subnet()
        _fileds = OpenstackFormats.sub_net['fileds']
        for i in subnetworks:
            _net = net_db.get_filter(db=db, filters={'net_uuid': i.network_id})
            new_data = {'net_id': _net.id}
            for k, v in _fileds.items():
                if k == "create_time":
                    dt_obj = datetime.strptime(eval(f'i.{v}'), "%Y-%m-%dT%H:%M:%SZ")
                    new_data[k] = int(dt_obj.timestamp())
                elif k == "dns_nameservers":
                    dns = eval(f'i.{v}')
                    new_data[k] = "\\n".join(dns)
                elif k == "allocation_pools":
                    pool = [item['start'] + ',' + item['end'] for item in eval(f'i.{v}')]
                    new_data[k] = "\\n".join(pool)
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
                subnet_db.create_one(db=db, obj_in=new_data)
    except Exception as e:
        print(e)


def get_net_port():
    try:
        netports = OpenstackActive.openstack_list_netports()
        _fileds = OpenstackFormats.net_port['fileds']
        for i in netports:
            if i.fixed_ips:
                subnet_uuid = i.fixed_ips[0]['subnet_id']
                ip = i.fixed_ips[0]['ip_address']
            else:
                subnet_uuid = ''
                ip = ''
            new_data = {'ip':ip,'subnet_uuid':subnet_uuid}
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
                network_port_db.create_one(db=db, obj_in=new_data)
    except Exception as e:
        print(e)


def main():
    # 显示命令提示符
    prompt = '(openstack) '
    parser = argparse.ArgumentParser(prog='oms.py', description='OMS command-line utility')
    # 添加顶级参数（可选）
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose mode')
    # 创建子命令解析器
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    # 创建 'user' 子命令解析器
    user_parser = subparsers.add_parser('user', help='User related commands')
    user_subparsers = user_parser.add_subparsers(dest='subcommand', help='Available user commands')
    # 创建 'user list' 子命令
    user_list_parser = user_subparsers.add_parser('list', help='List all users')
    # 创建 'user add' 子命令
    user_add_parser = user_subparsers.add_parser('add', help='Add a user')
    user_add_parser.add_argument('username', type=str, help='Username of the user')
    user_add_parser.add_argument('email', type=str, help='Email of the user')
    # 配置自动补全
    readline.set_completer_delims(' \t\n')
    readline.parse_and_bind('tab: complete')
    # print(OpenstackInstance.__table__.columns.keys())
    args = parser.parse_args()
    inspector = inspect(OpenstackInstance)
    columns = inspector.columns
    get_instance()
    # get_images()
    # get_volumes()
    # get_flavor()
    # get_net()
    # get_subnet()
    get_net_port()


if __name__ == '__main__':
    main()
