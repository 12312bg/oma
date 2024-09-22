import time
from apps.cloud.cruds.instance import safe_group_db, safe_group_rule_db, instance_db, volume_db, image_db, flavor_db, network_db, subnet_db, network_port_db, host_db, snapshots_db
from apps.cloud.cruds.cloud import cloud_zone_db
from apps.system.crud import project_db, region_db
# actions
from ..active.network import network_active
from ..active.instance import host_active
from ..active.snapshot import snapshot_active
from ..active import instance_active, volume_actives, image_actives, flavor_actives, netport_active, sub_network_active
from ..active.zone import project_action, zone_action, domain_action
# v2
from ..rsync.instance_sync import instance_sync
from ..rsync.volume_sync import volume_sync
from ..rsync.network_sync import network_sync, subnet_sync, netport_sync, group_sync, group_rule_sync
from ..rsync.image_sync import image_sync, flavor_sync
from ..rsync.host_sync import host_sync
from ..rsync.snapshots import snapshot_sync
from ..rsync.domain import project_sync, domain_sync, zone_sync
# openstack_auth
from ..openstakapis import get_openstacksdk
from ..active.openstack_except import exception_pass, exception_handler, exception_handler2


@exception_pass
def sync_instances(db, opensdk, update=False, two=False, cloud=None):
    instance = instance_active.openstack_list_instance(opensdk)
    instance_uuids = []
    for i in instance:
        instance_sync(i, db=db, opensdk=opensdk, update=update, instance_db=instance_db, cloud=cloud)
        instance_uuids.append(i.id)
    if two:
        for line in instance_db.get_data(db=db):
            if line.instance_uuid not in instance_uuids:
                instance_db.remove(db=db, id=line.id)


@exception_pass
def sync_volumes(db, opensdk, update=False, two=False, cloud=None):
    volumes = volume_actives.openstack_list_volume(opensdk)
    volumes_list = []
    print(volumes)
    for i in volumes:
        volume_sync(i, db=db, opensdk=opensdk, update=update, volume_db=volume_db, cloud=cloud)
        volumes_list.append(i.id)
    if two:
        for line in volume_db.get_data(db=db):
            if line.volume_uuid not in volumes_list:
                volume_db.remove(db=db, id=line.id)


@exception_pass
def sync_images(db, opensdk, update=False, two=False, cloud=None):
    images = image_actives.openstack_list_image(opensdk)
    images_list = []
    for i in images:
        image_sync(i, db=db, opensdk=opensdk, update=update, image_db=image_db, cloud=cloud)
        images_list.append(i.id)
    if two:
        for line in image_db.get_data(db=db):
            if line.image_uuid not in images_list:
                image_db.remove(db=db, id=line.id)


@exception_pass
def sync_flavors(db, opensdk, update=False, two=False, cloud=None):
    flavor = flavor_actives.openstack_list_flavor(opensdk)
    flavor_list = []
    for i in flavor:
        flavor_sync(i, db=db, opensdk=opensdk, update=update, flavor_db=flavor_db, cloud=cloud)
        flavor_list.append(i.id)
    if two:
        for line in flavor_db.get_data(db=db):
            if line.flavor_uuid not in flavor_list:
                flavor_db.remove(db=db, id=line.id)


@exception_pass
def sync_networks(db, opensdk, update=False, two=False, cloud=None):
    networks = network_active.openstack_list_net(opensdk)
    networks_list = []
    for i in networks:
        network_sync(i, db=db, opensdk=opensdk, update=update, network_db=network_db, cloud=cloud)
        networks_list.append(i.id)
    if two:
        for line in network_db.get_data(db=db):
            if line.net_uuid not in networks_list:
                network_db.remove(db=db, id=line.id)


@exception_pass
def sync_subnets(db, opensdk, update=False, two=False, cloud=None):
    subnetworks = sub_network_active.openstack_list_subnet(opensdk)
    subnet_list = []
    for i in subnetworks:
        subnet_sync(i, db=db, opensdk=opensdk, update=update, network_db=network_db, subnet_db=subnet_db, cloud=cloud)
        subnet_list.append(i.id)
    if two:
        for line in subnet_db.get_data(db=db):
            if line.subnet_uuid not in subnet_list:
                subnet_db.remove(db=db, id=line.id)


@exception_pass
def sync_netport(db, opensdk, update=False, two=False, cloud=None):
    netports = netport_active.openstack_list_netports(opensdk)
    netports_list = []
    for i in netports:
        netport_sync(i, db=db, opensdk=opensdk, update=update, network_port_db=network_port_db, cloud=cloud)
        netports_list.append(i.id)
    if two:
        for line in network_port_db.get_data(db=db):
            if line.port_uuid not in netports_list:
                network_port_db.remove(db=db, id=line.id)


@exception_pass
def sync_net_group(db, opensdk, update=False, two=False, cloud=None):
    admin_project = opensdk.conn.list_projects(name_or_id='admin')
    admin_project_id = admin_project[0].id
    groups = network_active.group_list(opensdk)
    # print(groups)
    groups_list = []
    for i in groups:
        if i.project_id == admin_project_id:
            group_sync(i, db=db, opensdk=opensdk, update=update, safe_group_db=safe_group_db, cloud=cloud)
            groups_list.append(i.id)
    if two:
        for group in safe_group_db.get_data(db=db):
            if group.group_uuid not in groups_list:
                safe_group_db.remove(db=db, id=group.id)


@exception_pass
def sync_net_group_rules(db, opensdk, update=False, two=False, cloud=None):
    rules = network_active.group_rule_list(opensdk)
    rules_list = []
    for i in rules:
        group_rule_sync(i, db=db, opensdk=opensdk, update=update, safe_group_rule_db=safe_group_rule_db, cloud=cloud)
        rules_list.append(i.id)
    if two:
        for rule in safe_group_rule_db.get_data(db=db):
            if rule.rule_uuid not in rules_list:
                safe_group_rule_db.remove(db=db, id=rule.id)


@exception_pass
def sync_host(db, opensdk, update=False, two=False, cloud=None):
    hosts = host_active.host_list(opensdk)
    host_list = []
    for i in hosts:
        i.zone_uuid = ""
        zones = zone_action.get_service(opensdk, **{"host": i.name})
        for zone in zones:
            if zone.name == "nova-compute":
                i.zone_uuid = zone.availability_zone
        host_sync(i, db=db, update=update, host_db=host_db, cloud=cloud)
        host_list.append(i.id)
    if two:
        for host in host_db.get_data(db=db):
            if host.host_uuid not in host_list:
                host_db.remove(db=db, id=host.id)


@exception_pass
def sync_snapshot(db, opensdk, update=False, two=False, cloud=None):
    snapshots = snapshot_active.get_list(opensdk)
    snapshot_list = []
    for i in snapshots:
        snapshot_sync(i, db=db, opensdk=opensdk, update=update, cloud=cloud)
        snapshot_list.append(i.id)
    if two:
        for snapshot in snapshots_db.get_data(db=db):
            if snapshot.snapshot_uuid not in snapshot_list:
                snapshots_db.remove(db=db, id=snapshot.id)


@exception_pass
def sync_project(db, opensdk, update=False, two=False, cloud=None):
    projects = project_action.get_project(opensdk)
    project_list = []
    for i in projects:
        project_sync(i, db=db, opensdk=opensdk, update=update, project_db=project_db, cloud=cloud)
        project_list.append(i.id)


def sync_domain(db, opensdk, update=False, two=False, cloud=None):
    domains = domain_action.get_domain(opensdk)
    project_list = [i.domain_id for i in project_action.get_project(opensdk)]

    domain_list = []
    for i in domains:
        if i.id in project_list:
            domain_sync(i, db=db, update=update, domain_db=region_db, cloud=cloud)
            domain_list.append(i.id)


@exception_pass
def sync_zone(db, opensdk, update=False, two=False, cloud=None):
    zones = zone_action.get_zones(opensdk)
    zones_list = []
    for i in zones:
        zone_sync(i, db=db, update=update, zone_db=cloud_zone_db, cloud=cloud)
        zones_list.append(i.id)


def allsync(db, cloud):
    print(int(time.time()))
    opensdk = get_openstacksdk(cloud)
    sync_zone(db=db, opensdk=opensdk, cloud=cloud)
    sync_domain(db=db, opensdk=opensdk, cloud=cloud)
    sync_project(db=db, opensdk=opensdk, cloud=cloud)
    sync_instances(db=db, opensdk=opensdk, cloud=cloud)
    sync_volumes(db=db, opensdk=opensdk, cloud=cloud)
    sync_net_group(db=db, opensdk=opensdk, cloud=cloud)
    sync_net_group_rules(db=db, opensdk=opensdk, cloud=cloud)
    sync_host(db=db, opensdk=opensdk, cloud=cloud)
    sync_images(db=db, opensdk=opensdk, cloud=cloud)
    sync_flavors(db=db, opensdk=opensdk, cloud=cloud)
    sync_networks(db=db, opensdk=opensdk, cloud=cloud)
    sync_subnets(db=db, opensdk=opensdk, cloud=cloud)
    sync_netport(db=db, opensdk=opensdk, cloud=cloud)
    sync_snapshot(db=db, opensdk=opensdk, cloud=cloud)
    opensdk.close()

    print(int(time.time()))


def allupdate(db, cloud):
    opensdk = get_openstacksdk(cloud)
    # sync_instances(db=db, opensdk=opensdk, update=True, cloud=cloud)
    # sync_volumes(db=db, opensdk=opensdk, update=True, cloud=cloud)
    # sync_net_group_rules(db=db, opensdk=opensdk, update=True, cloud=cloud)
    # sync_host(db=db, opensdk=opensdk, update=True, cloud=cloud)
    # sync_images(db=db, opensdk=opensdk, update=True, cloud=cloud)
    # sync_flavors(db=db, opensdk=opensdk, update=True, cloud=cloud)
    sync_networks(db=db, opensdk=opensdk, update=True, cloud=cloud)
    sync_subnets(db=db, opensdk=opensdk, update=True, cloud=cloud)
    sync_netport(db=db, opensdk=opensdk, update=True, cloud=cloud)
    sync_snapshot(db=db, opensdk=opensdk, update=True, cloud=cloud)
# cinder:4830 nova:34776  neutron:25392
