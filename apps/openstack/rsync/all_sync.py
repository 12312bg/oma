import time
from apps.openstack.rsync.instance_sync import instance_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.rsync.network_sync import network_sync, subnet_sync, netport_sync, group_sync, group_rule_sync
from apps.openstack.rsync.image_sync import image_sync, flavor_sync
from apps.openstack.rsync.host_sync import host_sync
from apps.openstack.active.network import network_active
from apps.openstack.active.instance import host_active
from apps.openstack.active import instance_active, volume_actives, image_actives, flavor_actives, netport_active, sub_network_active
from apps.openstack.crud import safe_group_db
from utils.custom_log import my_logger


def sync_instances(db, opensdk, update=False):
    instance = instance_active.openstack_list_instance(opensdk)
    for i in instance:
        instance_sync(i, db=db, opensdk=opensdk, update=update)


def sync_volumes(db, opensdk, update=False):
    volumes = volume_actives.openstack_list_volume(opensdk)
    for i in volumes:
        print(i.id)
        volume_sync(i, db=db, opensdk=opensdk, update=update)


def sync_images(db, opensdk, update=False):
    images = image_actives.openstack_list_image(opensdk)
    for i in images:
        image_sync(i, db=db, opensdk=opensdk, update=update)


def sync_flavors(db, opensdk, update=False):
    flavor = flavor_actives.openstack_list_flavor(opensdk)
    for i in flavor:
        flavor_sync(i, db=db, opensdk=opensdk, update=update)


def sync_networks(db, opensdk, update=False):
    networks = network_active.openstack_list_net(opensdk)
    for i in networks:
        network_sync(i, db=db, opensdk=opensdk, update=update)


def sync_subnets(db, opensdk, update=False):
    subnetworks = sub_network_active.openstack_list_subnet(opensdk)
    for i in subnetworks:
        subnet_sync(i, db=db, opensdk=opensdk, update=update)


def sync_netport(db, opensdk, update=False):
    netports = netport_active.openstack_list_netports(opensdk)
    for i in netports:
        netport_sync(i, db=db, opensdk=opensdk, update=update)


def sync_net_group(db, opensdk, update=False, two=False):
    admin_project = opensdk.conn.list_projects(name_or_id='admin')
    admin_project_id = admin_project[0].id
    groups = network_active.group_list(opensdk, project_id=admin_project_id)
    groups_list = []
    for i in groups:
        if i.project_id == admin_project_id:
            group_sync(i, db=db, opensdk=opensdk, update=update)
            groups_list.append(i.id)
    if two:
        for group in safe_group_db.get_data(db=db):
            if group.group_uuid not in groups_list:
                safe_group_db.remove(db=db, id=group.id)


def sync_net_group_rules(db, opensdk, update=False):
    rules = network_active.group_rule_list(opensdk)
    for i in rules:
        group_rule_sync(i, db=db, opensdk=opensdk, update=update)


def sync_host(db, opensdk, update=False):
    hosts = host_active.host_list(opensdk)
    for i in hosts:
        host_sync(i, db=db, opensdk=opensdk, update=update)


def allsync(db, opensdk):
    print(int(time.time()))
    sync_instances(db=db, opensdk=opensdk)
    sync_volumes(db=db, opensdk=opensdk)
    sync_net_group(db=db, opensdk=opensdk, two=True)
    sync_net_group_rules(db=db, opensdk=opensdk)
    sync_host(db=db, opensdk=opensdk)
    sync_images(db=db, opensdk=opensdk)
    sync_flavors(db=db, opensdk=opensdk)
    sync_networks(db=db, opensdk=opensdk)
    sync_subnets(db=db, opensdk=opensdk)
    sync_netport(db=db, opensdk=opensdk)
    print(int(time.time()))


def allupdate(db, opensdk):
    print(int(time.time()))
    sync_instances(db=db, opensdk=opensdk, update=True)
    sync_volumes(db=db, opensdk=opensdk, update=True)
    # sync_net_group(db=db, opensdk=opensdk, update=True)
    sync_net_group_rules(db=db, opensdk=opensdk, update=True)
    sync_host(db=db, opensdk=opensdk, update=True)
    sync_images(db=db, opensdk=opensdk, update=True)
    sync_flavors(db=db, opensdk=opensdk, update=True)
    sync_networks(db=db, opensdk=opensdk, update=True)
    sync_subnets(db=db, opensdk=opensdk, update=True)
    sync_netport(db=db, opensdk=opensdk, update=True)
    print(int(time.time()))
