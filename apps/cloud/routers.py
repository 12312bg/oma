from fastapi import APIRouter, Depends
from .apis.cloud import cloud_router
from .apis.instance import instance_router
from .apis.flavor import flavor_router
from .apis.hosts import host_router
from .apis.networks import net_router
from .apis.volumes import volume_router
from .apis.images import image_router
from .apis.cloud import resource_router, zone_router
from .apis.snapshots import snapshot_router
from .apis.networkSafe import safe_router

cloud_routers = APIRouter(tags=['cloud'])
cloud_routers.include_router(cloud_router)
cloud_routers.include_router(zone_router)
cloud_routers.include_router(instance_router)
cloud_routers.include_router(flavor_router)
cloud_routers.include_router(host_router)
cloud_routers.include_router(net_router)
cloud_routers.include_router(safe_router)
cloud_routers.include_router(volume_router)
cloud_routers.include_router(image_router)
cloud_routers.include_router(snapshot_router)
cloud_routers.include_router(resource_router)
