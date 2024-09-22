# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  data_format.py
@time   :  2023/7/28  10:48
@version:  1.0
@Desc   :  None
"""
import time


class OpenstackFormats:
    host = {'fileds': {
        "vendor": "cpu_info.vendor",
        "host_ip": "host_ip",
        "hypervisor_type": "hypervisor_type",
        "hostname": "name",
        "name": "name",
        "status": "status",
        "disk_available": "disk_available",
        "local_disk_used": "local_disk_used",
        "local_disk_size": "local_disk_size",
        "local_disk_free": "local_disk_free",
        "memory_used": "memory_used",
        "memory_size": "memory_size",
        "memory_free": "memory_free",
        "running_vms": "running_vms",
        "vcpus_used": "vcpus_used",
        "vcpus": "vcpus",
        "host_uuid": "id",
        "zone_uuid": "zone_uuid"
    }, 'default': {'create_time': int(time.time()), "user_id": 1}}
    network = {
        'fileds': {
            "name": 'name',
            "is_admin_state_up": "is_admin_state_up",
            "is_shared": 'is_shared',
            "mtu": "mtu",
            "provider_network_type": "provider_network_type",
            "provider_physical_network": "provider_physical_network",
            "provider_segmentation_id": "provider_segmentation_id",
            "status": "status",
            "net_uuid": "id",
            "create_time": "created_at"
        },
        'default': {

        }
    }
    net_port = {
        "fileds": {
            "name": "name",
            "allowed_address_pairs": "allowed_address_pairs",
            "binding_host_id": "binding_host_id",
            "device_id": "device_id",
            "instance_uuid": "device_id",
            "device_owner": "device_owner",
            "mac_address": "mac_address",
            "network_id": "network_id",
            "port_uuid": "id",
            "fixed_ips": "fixed_ips",
            "status": "status",
            "create_time": "created_at",
        },
        "default": {}
    }
    sub_net = {
        "fileds": {
            "name": "name",
            "network_id": "network_id",
            "dns_nameservers": "dns_nameservers",
            "gateway_ip": "gateway_ip",
            "ip_version": "ip_version",
            "allocation_pools": "allocation_pools",
            "cidr": "cidr",
            "is_dhcp_enabled": "is_dhcp_enabled",
            "is_gateway_enabled": "is_gateway_enabled",
            "status": "status",
            "subnet_uuid": "id",
            "create_time": "created_at"
        },
        "default": {}
    }
    net_group = {'fileds': {
        'name': 'name',
        'group_uuid': 'id',
    }, 'default': {}}
    net_group_rule = {'fileds': {
        'direction': 'direction',
        'protocol': 'protocol',
        'ethertype': 'ether_type',
        'port_range_min': 'port_range_min',
        'port_range_max': 'port_range_max',
        'remote_ip_prefix': 'remote_ip_prefix',
        'remote_group_id': 'remote_group_id',
        'status': 'status',
        'security_group_id': 'security_group_id',
        'rule_uuid': 'id'
    }, 'default': {'status': 1}}
    instance_data = {
        'add': {
            'status': 'status',
            'instance_uuid': 'id',
            'name': 'name',
            'hostname': 'hostname',
            'image_uuid': 'image.id',
            'flavor_name': 'flavor.id',
            'flavor_uuid': 'flavor.id',
            'host_id': 'host_id',
            'ipv4': 'addresses',
            'ipv6': 'addresses',
            'networks_names': 'addresses',
            'instance_name': 'instance_name',
            "availability_zone": "availability_zone",
            "compute_host": "compute_host",
            'power_state': 'power_state',
            'ipv4_mac': 'addresses',
            'ipv6_mac': 'addresses',
            'ram': 'flavor.ram',
            "create_time": "created_at",
            'instance_ip': 'addresses',
            'disk': 'flavor.disk',
            'vcpus': 'flavor.vcpus',
        },
        'default': {
        }
    }
    images = {
        "fileds": {
            "name": 'name',
            "container_format": 'container_format',
            "disk_format": 'disk_format',
            "size": "size",
            'url': 'url',
            "status": "status",
            "visibility": "visibility",
            "os_distro": "os_distro",
            "os_version": "os_version",
            "hw_disk_bus": "hw_disk_bus",
            "hw_scsi_model": "hw_scsi_model",
            "hw_qemu_guest_agent": "hw_qemu_guest_agent",
            "image_uuid": "id",
            "create_time": "created_at",
            "hw_vif_model": "hw_vif_model",
            "hw_video_model": "hw_video_model",
            "hw_firmware_type": "properties.hw_firmware_type",
            "hw_cdrom_bus": "properties.hw_cdrom_bus",
            "os_type": "os_type",
            "image_type": "block_device_mapping"
        },
        "default": {'disk_format': 'raw'}
    }
    volume = {
        "fileds": {
            "volume_name": "name",
            "volume_type": "volume_type",
            "snapshot_id": "snapshot_id",
            "volume_uuid": "id",
            "instance_uuid": "attachments",
            "host": "host",
            "is_bootable": "is_bootable",
            "image_uuid": "image_id",
            "device_name": "attachments",
            "size": "size",
            "status": "status",
            "create_time": "created_at",
        },
        "default": {}
    }
    flavor = {
        "fileds": {
            "name": "name",
            "flavor_uuid": "id",
            "ram": "ram",
            "vcpus": "vcpus",
            "disk": "disk",
            "is_shared": "is_shared",
            "is_disabled": "is_disabled",
            "status": "status",
            "create_time": "create_time"
        },
        "default": {"is_shared": False, "status": "ACTIVE", "create_time": int(time.time())}
    }
    snapshot = {
        "filed": {
            "name": "name",
            "size": "size",
            "status": "status",
            "is_forced": "is_forced",
            "snapshot_uuid": "id",
            "volume_uuid": "volume_id",
            "progress": "progress",
            "create_time": "created_at"
        },
        "default": {}
    }
    project = {
        "filed": {
            "name": "name",
            "is_active": "is_enabled",
            "project_uuid": "id",
            "region_uuid": "domain_id"
        },
        "default": {}
    }
    zone = {
        "filed": {
            "name": "name",
            "is_active": 'state',
            "zone_uuid": 'name'
        },
        "default": {}
    }
    domain = {
        "filed": {
            "name": "name",
            "region_uuid": "id"
        },
        "default": {}
    }
