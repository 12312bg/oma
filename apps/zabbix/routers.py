from fastapi import APIRouter, Depends
from .views import zabbix_router
test_routers = APIRouter()
test_routers.include_router(zabbix_router)
