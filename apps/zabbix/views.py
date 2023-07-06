from fastapi import APIRouter, Depends
from utils.response import respon_200, respon_2000
from .lib import ZabbixData
from core.config import settings
zabbix_router = APIRouter(tags=['zabbix'])


@zabbix_router.post("/version", summary="zabbix version")
async def zabbix_version():
    data = {}
    return respon_2000(data=data)


@zabbix_router.post("/version1", summary="zabbix version")
async def zabbix_version2():
    zabbix = ZabbixData(
        zabbix_url=settings.ZABBI_HOST,
        username=settings.ZABBI_USER,
        password=settings.ZABBI_PWD)
    data = zabbix.get_hostname_list()
    return respon_2000(data=data)
