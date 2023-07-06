#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : respons
from typing import Any, Dict, Union, Optional, TypeVar
from sqlalchemy.orm import Session
from sqlalchemy import or_
import time
import os
from fastapi import HTTPException
from utils.exception import ExceptionStatus
import random

from db.base import CRUDBase
from .models import OpenstackImage, OpenstackHost, OpenstackFlavor, OpenstackResources, OpenstackInstance, OpenstackVolume, OpenstackNet,OpenstackSubNet
from .schemas import OpenstackHostCreate, OpenstackFlavorCreate, OpenstackInstanceCreate, OpenstackResourcesCreate, OpenstackImageCreate, OpenstackInstanceUpdate, \
    OpenstackNetUpdate, OpenstackNetCreate, OpenstackHostUpdate, OpenstackImageUpdate, OpenstackFlavorUpdate, OpenstackVolumeUpdate, OpenstackVolumeCreate, \
    OpenstackResourcesUpdate
from apps.common.security import get_password_hash, verify_password
from utils.tools import random_str
from db.database import Base
from core.config import settings
from fastapi.encoders import jsonable_encoder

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


instance_db = CRUDInstance(OpenstackInstance)
image_db = CRUDImages(OpenstackImage)
host_db = CRUDHost(OpenstackHost)
flavor_db = CRUDFlavor(OpenstackFlavor)
net_db = CRUDNet(OpenstackNet)
volume_db = CRUDVolumes(OpenstackVolume)
resource_db = CRUDResources(OpenstackResources)
