import time
from apps.openstack.rsync.instance_sync import instance_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.rsync.network_sync import network_sync, subnet_sync, netport_sync, group_sync, group_rule_sync
from apps.openstack.rsync.image_sync import image_sync, flavor_sync
from apps.openstack.rsync.host_sync import host_sync
from apps.openstack.rsync.snapshots import snapshot_sync
from apps.openstack.active.network import network_active
from apps.openstack.active.instance import host_active
from apps.openstack.active.snapshot import snapshot_active
from apps.openstack.active import instance_active, volume_actives, image_actives, flavor_actives, netport_active, sub_network_active
from apps.openstack.crud import safe_group_db, safe_group_rule_db, instance_db, volume_db, image_db, flavor_db, net_db, subnet_db, network_port_db, host_db, snapshots_db
from utils.custom_log import my_logger


def sync_instances(db, opensdk, update=False, two=False):
    instance = instance_active.openstack_list_instance(opensdk)
    instance_uuids = []
    for i in instance:
        instance_sync(i, db=db, opensdk=opensdk, update=update)
        instance_uuids.append(i.id)
    if two:
        for line in instance_db.get_data(db=db):
            if line.instance_uuid not in instance_uuids:
                instance_db.remove(db=db, id=line.id)


def sync_volumes(db, opensdk, update=False, two=False):
    volumes = volume_actives.openstack_list_volume(opensdk)
    volumes_list = []
    for i in volumes:
        volume_sync(i, db=db, opensdk=opensdk, update=update)
        volumes_list.append(i.id)
    if two:
        for line in volume_db.get_data(db=db):
            if line.volume_uuid not in volumes_list:
                volume_db.remove(db=db, id=line.id)


def sync_images(db, opensdk, update=False, two=False):
    images = image_actives.openstack_list_image(opensdk)
    images_list = []
    for i in images:
        image_sync(i, db=db, opensdk=opensdk, update=update)
        images_list.append(i.id)
    if two:
        for line in image_db.get_data(db=db):
            if line.image_uuid not in images_list:
                image_db.remove(db=db, id=line.id)


def sync_flavors(db, opensdk, update=False, two=False):
    flavor = flavor_actives.openstack_list_flavor(opensdk)
    flavor_list = []
    for i in flavor:
        flavor_sync(i, db=db, opensdk=opensdk, update=update)
        flavor_list.append(i.id)
    if two:
        for line in flavor_db.get_data(db=db):
            if line.flavor_uuid not in flavor_list:
                flavor_db.remove(db=db, id=line.id)


def sync_networks(db, opensdk, update=False, two=False):
    networks = network_active.openstack_list_net(opensdk)
    networks_list = []
    for i in networks:
        network_sync(i, db=db, opensdk=opensdk, update=update)
        networks_list.append(i.id)
    if two:
        for line in net_db.get_data(db=db):
            if line.net_uuid not in networks_list:
                net_db.remove(db=db, id=line.id)


def sync_subnets(db, opensdk, update=False, two=False):
    subnetworks = sub_network_active.openstack_list_subnet(opensdk)
    subnet_list = []
    for i in subnetworks:
        subnet_sync(i, db=db, opensdk=opensdk, update=update)
        subnet_list.append(i.id)
    if two:
        for line in subnet_db.get_data(db=db):
            if line.subnet_uuid not in subnet_list:
                subnet_db.remove(db=db, id=line.id)


def sync_netport(db, opensdk, update=False, two=False):
    netports = netport_active.openstack_list_netports(opensdk)
    netports_list = []
    for i in netports:
        netport_sync(i, db=db, opensdk=opensdk, update=update)
        netports_list.append(i.id)
    if two:
        for line in network_port_db.get_data(db=db):
            if line.port_uuid not in netports_list:
                network_port_db.remove(db=db, id=line.id)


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


def sync_net_group_rules(db, opensdk, update=False, two=False):
    rules = network_active.group_rule_list(opensdk)
    rules_list = []
    for i in rules:
        group_rule_sync(i, db=db, opensdk=opensdk, update=update)
        rules_list.append(i.id)
    if two:
        for rule in safe_group_rule_db.get_data(db=db):
            if rule.rule_uuid not in rules_list:
                safe_group_rule_db.remove(db=db, id=rule.id)


def sync_host(db, opensdk, update=False, two=False):
    hosts = host_active.host_list(opensdk)
    host_list = []
    for i in hosts:
        host_sync(i, db=db, opensdk=opensdk, update=update)
        host_list.append(i.id)
    if two:
        for host in host_db.get_data(db=db):
            if host.host_uuid not in host_list:
                host_db.remove(db=db, id=host.id)


def sync_snapshot(db, opensdk, update=False, two=False):
    snapshots = snapshot_active.get_list(opensdk)
    snapshot_list = []
    for i in snapshots:
        snapshot_sync(i, db=db, opensdk=opensdk, update=update)
        snapshot_list.append(i.id)
    if two:
        for snapshot in snapshots_db.get_data(db=db):
            if snapshot.snapshot_uuid not in snapshot_list:
                snapshots_db.remove(db=db, id=snapshot.id)


def allsync(db, opensdk):
    print(int(time.time()))

    sync_instances(db=db, opensdk=opensdk, two=True)
    sync_volumes(db=db, opensdk=opensdk, two=True)
    sync_net_group(db=db, opensdk=opensdk, two=True)
    sync_net_group_rules(db=db, opensdk=opensdk, two=True)
    sync_host(db=db, opensdk=opensdk, two=True)
    sync_images(db=db, opensdk=opensdk, two=True)
    sync_flavors(db=db, opensdk=opensdk, two=True)
    sync_networks(db=db, opensdk=opensdk, two=True)
    sync_subnets(db=db, opensdk=opensdk, two=True)
    sync_netport(db=db, opensdk=opensdk, two=True)
    sync_snapshot(db=db, opensdk=opensdk, two=True)

    print(int(time.time()))


def allupdate(db, opensdk):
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
    sync_snapshot(db=db, opensdk=opensdk, update=True)
