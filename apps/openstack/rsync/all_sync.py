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


def sync_instances(update=False):
    instance = instance_active.openstack_list_instance()
    for i in instance:
        instance_sync(i, update=update)


def sync_volumes(update=False):
    volumes = volume_actives.openstack_list_volume()
    for i in volumes:
        volume_sync(i, update=update)


def sync_images(update=False):
    images = image_actives.openstack_list_image()
    for i in images:
        image_sync(i, update=update)


def sync_flavors(update=False):
    flavor = flavor_actives.openstack_list_flavor()
    for i in flavor:
        flavor_sync(i, update=update)


def sync_networks(update=False):
    networks = network_active.openstack_list_net()
    for i in networks:
        network_sync(i, update=update)


def sync_subnets(update=False):
    subnetworks = sub_network_active.openstack_list_subnet()
    for i in subnetworks:
        subnet_sync(i, update=update)


def sync_netport(update=False):
    netports = netport_active.openstack_list_netports()
    for i in netports:
        netport_sync(i, update=update)


def sync_net_group(update=False):
    groups = network_active.group_list()
    for i in groups:
        group_sync(i, update=update)


def sync_net_group_rules(update=False):
    rules = network_active.group_rule_list()
    for i in rules:
        group_rule_sync(i, update=update)


def sync_host(update=False):
    hosts = host_active.host_list()
    for i in hosts:
        host_sync(i, update=update)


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


def allupdate():
    print(int(time.time()))
    sync_instances(update=True)
    sync_volumes(update=True)
    sync_net_group(update=True)
    sync_net_group_rules(update=True)
    sync_host(update=True)
    sync_images(update=True)
    sync_flavors(update=True)
    sync_networks(update=True)
    sync_subnets(update=True)
    sync_netport(update=True)
    print(int(time.time()))
