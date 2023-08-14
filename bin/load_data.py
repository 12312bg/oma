# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  load_data.py
@time   :  2023/8/14  22:04
@version:  1.0
@Desc   :  None
"""
import time
from apps.openstack.rsync.instance_sync import instance_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.rsync.network_sync import network_sync, subnet_sync, netport_sync, group_sync, group_rule_sync
from apps.openstack.rsync.image_sync import image_sync, flavor_sync
from apps.openstack.rsync.host_sync import host_sync
from apps.openstack.active.network import network_active
from apps.openstack.active.instance import host_active
from apps.openstack.active import instance_active, volume_actives, image_actives, flavor_actives, netport_active, sub_network_active
from utils.custom_log import my_logger


def sync_instances():
    instance = instance_active.openstack_list_instance()
    for i in instance:
        instance_sync(i)


def sync_volumes():
    volumes = volume_actives.openstack_list_volume()
    for i in volumes:
        volume_sync(i)


def sync_images():
    images = image_actives.openstack_list_image()
    for i in images:
        image_sync(i)


def sync_flavors():
    flavor = flavor_actives.openstack_list_flavor()
    for i in flavor:
        flavor_sync(i)


def sync_networks():
    networks = network_active.openstack_list_net()
    for i in networks:
        network_sync(i)


def sync_subnets():
    subnetworks = sub_network_active.openstack_list_subnet()
    for i in subnetworks:
        subnet_sync(i)


def sync_netport():
    netports = netport_active.openstack_list_netports()
    for i in netports:
        netport_sync(i)


def sync_net_group():
    groups = network_active.group_list()
    for i in groups:
        group_sync(i)


def sync_net_group_rules():
    rules = network_active.group_rule_list()
    for i in rules:
        group_rule_sync(i)


def sync_host():
    hosts = host_active.host_list()
    for i in hosts:
        host_sync(i)


def allsync():
    print(int(time.time()))
    sync_instances()
    sync_volumes()
    sync_net_group()
    sync_net_group_rules()
    sync_host()
    sync_images()
    sync_flavors()
    sync_networks()
    sync_subnets()
    sync_netport()
    print(int(time.time()))

if __name__ == "__main__":
    allsync()