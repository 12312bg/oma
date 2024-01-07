#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : respons
from typing import Any, Dict, Union, Optional, TypeVar

from db.base import CRUDBase
from .models import OpenstackImage, OpenstackHost, OpenstackFlavor, OpenstackResources, OpenstackInstance, OpenstackVolume, OpenstackNet, \
    OpenstackSubNet, Cluster, OpenstackGroup, OpenstackGroupRule, NetworkNat, OpenstackNetPorts, OpenstackSnapshots
from .schemas import OpenstackHostCreate, OpenstackFlavorCreate, OpenstackInstanceCreate, OpenstackResourcesCreate, OpenstackImageCreate, \
    OpenstackInstanceUpdate, \
    OpenstackNetUpdate, OpenstackNetCreate, OpenstackHostUpdate, OpenstackImageUpdate, OpenstackFlavorUpdate, OpenstackVolumeUpdate, \
    OpenstackVolumeCreate, \
    OpenstackResourcesUpdate, ClusterCreate, ClusterUpdate, OpenstackSubNetCreate, OpenstackSubNetUpdate, OpenstackGroupUpdate, OpenstackGroupCreate, \
    OpenstackGroupRuleUpdate, OpenstackGroupRuleCreate, OpenstackNatCreate, OpenstackNatUpdate, OpenstackNetPortCreate, \
    OpenstackNetPortUpdate, OpenstackSnapshotsUpdate, OpenstackSnapshotsCreate
from db.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class CRUDInstance(CRUDBase[OpenstackInstance, OpenstackInstanceCreate, OpenstackInstanceUpdate]):
    pass


class CRUDImages(CRUDBase[OpenstackImage, OpenstackImageCreate, OpenstackImageUpdate]):
    pass


class CRUDNet(CRUDBase[OpenstackNet, OpenstackNetCreate, OpenstackNetUpdate]):
    pass


class CRUDHost(CRUDBase[OpenstackHost, OpenstackHostCreate, OpenstackHostUpdate]):
    pass


class CRUDFlavor(CRUDBase[OpenstackFlavor, OpenstackFlavorCreate, OpenstackFlavorUpdate]):
    pass


class CRUDResources(CRUDBase[OpenstackResources, OpenstackResourcesCreate, OpenstackResourcesUpdate]):
    pass


class CRUDVolumes(CRUDBase[OpenstackVolume, OpenstackVolumeCreate, OpenstackVolumeUpdate]):
    pass


class CRUDSubNet(CRUDBase[OpenstackSubNet, OpenstackSubNetCreate, OpenstackSubNetUpdate]):
    pass


class CRUDCloud(CRUDBase[Cluster, ClusterCreate, ClusterUpdate]):
    pass


class CRUDSafeGroup(CRUDBase[OpenstackGroup, OpenstackGroupCreate, OpenstackGroupUpdate]):
    pass


class CRUDSafeGroupRule(CRUDBase[OpenstackGroupRule, OpenstackGroupRuleCreate, OpenstackGroupRuleUpdate]):
    pass


class CRUDNetworkNat(CRUDBase[NetworkNat, OpenstackNatCreate, OpenstackNatUpdate]):
    pass


class CRUDNetworkPort(CRUDBase[OpenstackNetPorts, OpenstackNetPortCreate, OpenstackNetPortUpdate]):
    pass


class CRUDSnapshots(CRUDBase[OpenstackSnapshots, OpenstackSnapshotsCreate, OpenstackSnapshotsUpdate]):
    pass


instance_db = CRUDInstance(OpenstackInstance)
image_db = CRUDImages(OpenstackImage)
host_db = CRUDHost(OpenstackHost)
flavor_db = CRUDFlavor(OpenstackFlavor)
net_db = CRUDNet(OpenstackNet)
subnet_db = CRUDSubNet(OpenstackSubNet)
volume_db = CRUDVolumes(OpenstackVolume)
resource_db = CRUDResources(OpenstackResources)
cluster_db = CRUDCloud(Cluster)
safe_group_db = CRUDSafeGroup(OpenstackGroup)
safe_group_rule_db = CRUDSafeGroupRule(OpenstackGroupRule)
network_nat_db = CRUDNetworkNat(NetworkNat)
network_port_db = CRUDNetworkPort(OpenstackNetPorts)
snapshots_db = CRUDSnapshots(OpenstackSnapshots)
