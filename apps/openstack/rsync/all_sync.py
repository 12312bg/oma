import time
from apps.openstack.openstack_active import OpenstackActive
from apps.openstack.rsync.instance_sync import instance_sync
from apps.openstack.rsync.volume_sync import volume_sync
from apps.openstack.rsync.network_sync import network_sync, subnet_sync, netport_sync
from apps.openstack.rsync.image_sync import image_sync, flavor_sync
from utils.custom_log import my_logger


def sync_instances():
    instance = OpenstackActive.openstack_list_instance()
    for i in instance:
        instance_sync(i)


def sync_volumes():
    volumes = OpenstackActive.openstack_list_volume()
    for i in volumes:
        volume_sync(i)


def sync_images():
    images = OpenstackActive.openstack_list_image()
    for i in images:
        image_sync(i)


def sync_flavors():
    flavor = OpenstackActive.openstack_list_flavor()
    for i in flavor:
        flavor_sync(i)


def sync_networks():
    networks = OpenstackActive.openstack_list_net()
    for i in networks:
        network_sync(i)


def sync_subnets():
    subnetworks = OpenstackActive.openstack_list_subnet()
    for i in subnetworks:
        subnet_sync(i)


def sync_netport():
    netports = OpenstackActive.openstack_list_netports()
    for i in netports:
        netport_sync(i)


print(int(time.time()))
sync_instances()
# sync_volumes()
# sync_images()
# sync_flavors()
# sync_networks()
# sync_subnets()
# sync_netport()
print(int(time.time()))
