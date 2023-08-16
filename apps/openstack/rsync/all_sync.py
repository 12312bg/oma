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
from db.database import get_dbs


def sync_instances(db, update=False):
    instance = instance_active.openstack_list_instance()
    for i in instance:
        instance_sync(i, db=db, update=update)


def sync_volumes(db, update=False):
    volumes = volume_actives.openstack_list_volume()
    for i in volumes:
        volume_sync(i, db=db, update=update)


def sync_images(db, update=False):
    images = image_actives.openstack_list_image()
    for i in images:
        image_sync(i, db=db, update=update)


def sync_flavors(db, update=False):
    flavor = flavor_actives.openstack_list_flavor()
    for i in flavor:
        flavor_sync(i, db=db, update=update)


def sync_networks(db, update=False):
    networks = network_active.openstack_list_net()
    for i in networks:
        network_sync(i, db=db, update=update)


def sync_subnets(db, update=False):
    subnetworks = sub_network_active.openstack_list_subnet()
    for i in subnetworks:
        subnet_sync(i, db=db, update=update)


def sync_netport(db, update=False):
    netports = netport_active.openstack_list_netports()
    for i in netports:
        netport_sync(i, db=db, update=update)


def sync_net_group(db, update=False):
    groups = network_active.group_list()
    for i in groups:
        group_sync(i, db=db, update=update)


def sync_net_group_rules(db, update=False):
    rules = network_active.group_rule_list()
    for i in rules:
        group_rule_sync(i, db=db, update=update)


def sync_host(db, update=False):
    hosts = host_active.host_list()
    for i in hosts:
        host_sync(i, db=db, update=update)


def allsync():
    print(int(time.time()))
    sync_instances(db=get_dbs())
    sync_volumes(db=get_dbs())
    sync_net_group(db=get_dbs())
    sync_net_group_rules(db=get_dbs())
    sync_host(db=get_dbs())
    sync_images(db=get_dbs())
    sync_flavors(db=get_dbs())
    sync_networks(db=get_dbs())
    sync_subnets(db=get_dbs())
    sync_netport(db=get_dbs())
    print(int(time.time()))


def allupdate(db):
    print(int(time.time()))
    sync_instances(db=db, update=True)
    sync_volumes(db=db, update=True)
    sync_net_group(db=db, update=True)
    sync_net_group_rules(db=db, update=True)
    sync_host(db=db, update=True)
    sync_images(db=db, update=True)
    sync_flavors(db=db, update=True)
    sync_networks(db=db, update=True)
    sync_subnets(db=db, update=True)
    sync_netport(db=db, update=True)
    print(int(time.time()))
