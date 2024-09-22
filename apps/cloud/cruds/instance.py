#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : respons
from typing import Any, Dict, Union, Optional, TypeVar

from db.base import CRUDBase
from ..models import *
from ..schemas.schemas import *

from db.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class CRUDInstance(CRUDBase[CloudInstance, CloudInstanceCreate, CloudInstanceUpdate]):
    pass


class CRUDImages(CRUDBase[CloudImage, CloudImageCreate, CloudImageUpdate]):
    pass


class CRUDNet(CRUDBase[CloudNetwork, CloudNetCreate, CloudNetUpdate]):
    pass


class CRUDHost(CRUDBase[CloudHost, CloudHostCreate, CloudHostUpdate]):
    pass


class CRUDFlavor(CRUDBase[CloudFlavor, CloudFlavorCreate, CloudFlavorUpdate]):
    pass


class CRUDVolumes(CRUDBase[CloudVolume, CloudVolumeCreate, CloudVolumeUpdate]):
    pass


class CRUDSubNet(CRUDBase[CloudSubNet, CloudSubNetCreate, CloudSubNetUpdate]):
    pass


class CRUDSafeGroup(CRUDBase[CloudNetGroup, CloudGroupCreate, CloudGroupUpdate]):
    pass


class CRUDSafeGroupRule(CRUDBase[CloudGroupRule, CloudGroupRuleCreate, CloudGroupRuleUpdate]):
    pass


class CRUDNetworkPort(CRUDBase[CloudNetPorts, CloudNetPortCreate, CloudNetPortUpdate]):
    pass


class CRUDSnapshots(CRUDBase[CloudSnapshots, CloudSnapshotsCreate, CloudSnapshotsUpdate]):
    pass


instance_db = CRUDInstance(CloudInstance)
image_db = CRUDImages(CloudImage)
host_db = CRUDHost(CloudHost)
flavor_db = CRUDFlavor(CloudFlavor)
network_db = CRUDNet(CloudNetwork)
subnet_db = CRUDSubNet(CloudSubNet)
volume_db = CRUDVolumes(CloudVolume)
safe_group_db = CRUDSafeGroup(CloudNetGroup)
safe_group_rule_db = CRUDSafeGroupRule(CloudGroupRule)
network_port_db = CRUDNetworkPort(CloudNetPorts)
snapshots_db = CRUDSnapshots(CloudSnapshots)
