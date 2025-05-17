import time
from fastapi.encoders import jsonable_encoder
from sqlalchemy import extract, func, select
from fastapi import APIRouter, Depends, BackgroundTasks
from db.database import get_db
from utils.response import respon_200, respon_2000
from apps.common.depends import check_permission, get_active_user

from ..schemas.cloud import CloudCreate, CloudUpdate, PageList, CloudTypeCreate, DataDelete, DataInfo, CloudResourcesCreate, CloudResourcesUpdate
from ..cruds.cloud import cloud_db, cloud_type_db, cloud_resource_db, cloud_zone_db
from ..cruds.instance import instance_db, image_db, network_db, network_port_db, volume_db, host_db
from apps.cloud.models.instance import CloudInstance
from ..services.cloud import cloud_rsync
from .. import users_db
from .libs import get_cloud

cloud_router = APIRouter(tags=['cloud'])
resource_router = APIRouter(tags=['resource'])
zone_router = APIRouter(tags=['zone'])


@cloud_router.post("/cloud/list", summary="云账号列表==>cloud:account:list")
async def cloud_list(request_data: PageList, db=Depends(get_db)):
    cloud_obj = cloud_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in cloud_obj['dataList']:
        cloud_type = cloud_type_db.get_filter(db=db, filters={'type': i.type})
        i.icon = cloud_type.icon
    return respon_200(data=cloud_obj)


@zone_router.post("/zone/list", summary="云账号列表==>cloud:account:list")
async def cloud_list(request_data: PageList, db=Depends(get_db)):
    cloud_obj = cloud_zone_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in cloud_obj['dataList']:
        cloud = get_cloud(i.cloud_id, db)
        i.cloud_name = cloud['cloud_name']
        i.icon = cloud['cloud_icon']
        i.cloud_type = cloud['cloud_type']
    return respon_200(data=cloud_obj)


@cloud_router.get("/cloud/info/", summary="云账号列表==>cloud:account:info")
async def cloud_info(id: int, db=Depends(get_db)):
    cloud_obj = cloud_db.get_one(db=db, id=id)
    return respon_200(data=cloud_obj)


@cloud_router.post("/cloud/add", summary="云账号添加==>cloud:account:add")
async def cloud_add(request_data: CloudCreate, db=Depends(get_db)):
    request_data.create_time = int(time.time())
    cloud_obj = cloud_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=cloud_obj)


@cloud_router.post("/cloud/update", summary="云账号添加==>cloud:account:update")
async def cloud_update(request_data: CloudUpdate, db=Depends(get_db)):
    db_obj = cloud_db.get(db=db, id=request_data.id)
    cloud_obj = cloud_db.update_one(db=db, db_obj=db_obj, obj_in=request_data)
    return respon_200(data=cloud_obj)


@cloud_router.post("/cloud/active", summary="云账号添加==>cloud:account:active")
async def cloud_update(request_data: CloudUpdate, db=Depends(get_db)):
    db_obj = cloud_db.get(db=db, id=request_data.id)
    cloud_obj = cloud_db.update_one(db=db, db_obj=db_obj, obj_in={'is_active': request_data.is_active})
    return respon_200(data=cloud_obj)


@cloud_router.post("/cloud/delete", summary="云账号删除==>cloud:account:add")
async def cloud_delete(request_data: DataDelete, db=Depends(get_db)):
    print(jsonable_encoder(request_data))
    for i in request_data.ids:
        cloud_obj = cloud_db.remove(db=db, id=i)
    return respon_200(data="")


@cloud_router.get("/cloud/type/list", summary="云账号==>cloud:account:list")
async def cloud_type_list(page=0, size=10, db=Depends(get_db)):
    cloud_type_obj = cloud_type_db.get_list(db=db, page=page, size=size, filters={'is_disabled': 0})
    return respon_200(data=cloud_type_obj)


@cloud_router.post("/cloud/type/add", summary="云账号==>cloud:account:list")
async def cloud_type_add(request_data: CloudTypeCreate, db=Depends(get_db)):
    cloud_type_obj = cloud_type_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=cloud_type_obj)


@cloud_router.post("/cloud/rsync", summary="云账号同步==>cloud:account:rsync")
async def cloud_data_rsync(background_tasks: BackgroundTasks, request_data: DataInfo, db=Depends(get_db)):
    cloud_obj = cloud_db.get(db=db, id=request_data.id)
    background_tasks.add_task(cloud_rsync, db, cloud_obj)
    cloud_db.update_one(db=db, obj_in={'status': 'rsync'}, db_obj=cloud_obj)
    return respon_200(data=cloud_obj, code=2100, msg='同步执行')


# resource_router
@resource_router.post("/resource/list", summary="资源列表", dependencies=[Depends(check_permission(["vms:resource:list"]))])
async def resource_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cloud_resource_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@resource_router.post("/resource/add", summary="资源添加", dependencies=[Depends(check_permission(["vms:resource:add"]))])
async def resource_add(request_data: CloudResourcesCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cloud_resource_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@resource_router.post("/resource/delete", summary="资源删除", dependencies=[Depends(check_permission(["vms:resource:delete"]))])
async def resource_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cloud_resource_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/resource/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:resource:info"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = cloud_resource_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@resource_router.post("/resource/update", summary="资源更新", dependencies=[Depends(check_permission(["cloud:resource:update"]))])
async def resource_update(request_data: CloudResourcesUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    res = cloud_resource_db.get_filter(db=db, filters={'user_id': request_data.id})
    request_data.user_id = request_data.id
    if request_data.resource:
        request_data.resource.user_id = request_data.id
        update_data = request_data.resource
    else:
        update_data = request_data
    if res:
        data = cloud_resource_db.update_one(db=db, db_obj=res, obj_in=update_data)
    else:
        data = cloud_resource_db.create_one(db=db, obj_in=update_data)
    return respon_200(data=data)


@resource_router.post("/home/info", summary="资源详情")
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    _resource = cloud_resource_db.get_filter(db=db, filters={'user_id': _user.id})
    if not _resource:
        _resource = cloud_resource_db.create_one(db=db, obj_in={'mem': 0, 'cpu': 0, 'volume': 0, 'user_id': _user.id})
    _instance = instance_db.get_list(db=db, page=0, filters={'user_id': _user.id})
    total_mem = jsonable_encoder(_resource.mem)
    total_cpu = jsonable_encoder(_resource.cpu)
    total_disk = jsonable_encoder(_resource.volume)
    used_mem = 0
    used_cpu = 0
    used_disk = 0
    for i in _instance['dataList']:
        if i.ram is None:
            i.ram = 0
        if i.vcpus is None:
            i.vcpus = 0
        if i.disk is None:
            i.disk = 0
        used_mem = used_mem + i.ram
        used_cpu = used_cpu + i.vcpus
        used_disk = used_disk + i.disk
    if total_mem != 0:
        mem_used_rate = used_mem / total_mem * 100
    else:
        mem_used_rate = total_mem
    if total_cpu != 0:
        cpu_used_rate = used_cpu / total_cpu * 100
    else:
        cpu_used_rate = total_cpu
    if total_disk != 0:
        if total_disk is None:
            disk_used_rate = 0
        else:
            disk_used_rate = used_disk / total_disk * 100
    else:
        disk_used_rate = total_disk

    cpu_data = {'type': 'cpu', 'type-text': 'cpu', 'data': {'total': total_cpu, 'used': used_cpu, "usedRate": cpu_used_rate}, 'unit': '核'}
    ram_data = {'type': 'ram', 'type-text': '内存', 'data': {'total': total_mem, 'used': used_mem, 'usedRate': mem_used_rate}, 'unit': 'G'}
    disk_data = {'type': 'disk', 'type-text': '存储', 'data': {'total': total_disk, 'used': used_disk, 'usedRate': disk_used_rate},
                 'unit': 'G'}

    used_data = [cpu_data, ram_data, disk_data]
    instance_number = instance_db.get_count(db=db, filters={'user_id': _user.id})
    host_number = host_db.get_count(db=db)
    image_number = image_db.get_count(db=db, filters={'user_id': _user.id})
    network_number = network_db.get_count(db=db, filters={'user_id': _user.id})
    volume_number = volume_db.get_count(db=db, filters={'user_id': _user.id})
    data_info = [
        {
            "desc": '云账号',
            "num": 1,
            "icon": "fluent-color:cloud-words-48"
        },
        {
            "desc": '云主机',
            "num": instance_number,
            "icon": "fluent-color:laptop-48"
        },
        {
            "desc": '磁盘',
            "num": volume_number,
            "icon": "fluent-color:book-database-24"
        },
        {
            "desc": '宿主机',
            "num": host_number,
            "icon": "fluent-color:phone-24"
        },
        {
            "desc": '网络',
            "num": network_number,
            "icon": "fluent-color:org-32"
        }, {
            "desc": '镜像',
            "num": image_number,
            "icon": "fluent-color:database-32"
        }
    ]
    data_new = {'data_info': data_info, 'resource': jsonable_encoder(_resource), 'used_data': used_data}
    return respon_2000(data=data_new)


@resource_router.post("/dashboard/info", summary="基础信息")
async def dashboard_info(db=Depends(get_db), _user=Depends(get_active_user)):
    instance_number = instance_db.get_count(db=db, filters={'user_id': _user.id})
    host_number = host_db.get_count(db=db)
    image_number = image_db.get_count(db=db, filters={'user_id': _user.id})
    network_number = network_db.get_count(db=db, filters={'user_id': _user.id})
    volume_number = volume_db.get_count(db=db, filters={'user_id': _user.id})
    data_info = [
        {
            "desc": '云账号',
            "num": 1
        },
        {
            "desc": '云主机',
            "num": instance_number
        },
        {
            "desc": '磁盘',
            "num": volume_number
        },
        {
            "desc": '宿主机',
            "num": host_number
        },
        {
            "desc": '网络',
            "num": network_number
        }, {
            "desc": '镜像',
            "num": image_number
        }
    ]
    return respon_2000(data=data_info)


@resource_router.post("/dashboard/instance/bar", summary="instance")
async def dashboard_instance(db=Depends(get_db), _user=Depends(get_active_user)):
    year = 2024
    month = 6
    new_data = {'xAxis': [], 'series': [], "legend": ['云主机']}
    date_expr = func.from_unixtime(CloudInstance.create_time)
    year_cond = extract('year', date_expr) == year
    month_str = func.date_format(date_expr, '%Y-%m')
    data = db.query(func.date_format(func.from_unixtime(CloudInstance.create_time), '%Y-%m').label('month'),
                    func.count('month').label('month_count')).filter(year_cond).group_by('month', CloudInstance.id).all()
    # 生成全年月份列表
    all_months = [f"{year}-{m:02d}" for m in range(1, 13)]
    db_data = {row.month: row.month_count for row in data}
    # 补全缺失月份数据
    sorted_months = sorted(all_months)
    filled_data = [
        (month, db_data.get(month, 0))
        for month in sorted_months
    ]
    new_data = {
        'xAxis': [m for m, _ in filled_data],
        'series': {'name': "云主机", 'data': [c for _, c in filled_data]},
        "legend": ['云主机']
    }
    return respon_2000(data=new_data)


@resource_router.post("/dashboard/instance/pie", summary="instance")
async def dashboard_instance(db=Depends(get_db), _user=Depends(get_active_user)):
    _instance_run = instance_db.get_count(db=db, filters={'user_id': _user.id, 'status': 'ACTIVE'})
    _instance_shutdown = instance_db.get_count(db=db, filters={'user_id': _user.id, 'status': 'SHUTOFF'})
    _instance = instance_db.get_count(db=db, filters={'user_id': _user.id})
    data = {'columns': ['name', 'value'], 'rows': [{'name': '运行', "value": _instance_run},
                                                   {'name': '关机', 'value': _instance_shutdown},
                                                   {'name': '其他', 'value': _instance - _instance_shutdown - _instance_run}]}
    return respon_2000(data=data)


@resource_router.post("/rsync/update", summary="资源详情")
async def resource_info(db=Depends(get_db)):
    cloud_obj = cloud_db.get_filter(db=db, filters={})
    if cloud_obj:
        cloud_rsync(db=db, cloud=cloud_obj)
    else:
        pass
    return respon_200(data='')


@resource_router.post("/rsync/info", summary="资源详情", dependencies=[Depends(check_permission(["vms:rsync:all"]))])
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    cloud_obj = cloud_db.get(db=db, id=request_data.id)
    cloud_rsync(db=db, cloud=cloud_obj)
    return respon_200(data='')


@resource_router.post("/resource/available", summary="可用资源")
async def resource_info(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    total_ram = 0
    total_cpu = 0
    total_disk = 0
    new_ram = 0
    new_cpu = 0
    new_disk = 0
    try:
        _host = host_db.get_list(db=db, page=0)
        for i in _host['dataList']:
            if i.ram_allocation_ratio:
                ram_allocation_ratio = i.ram_allocation_ratio
            else:
                ram_allocation_ratio = 1
            if i.cpu_allocation_ratio:
                cpu_allocation_ratio = i.cpu_allocation_ratio
            else:
                cpu_allocation_ratio = 1
            total_ram = total_ram + i.memory_size * ram_allocation_ratio
            total_cpu = total_cpu + i.vcpus * cpu_allocation_ratio
            total_disk = total_disk + i.local_disk_size
        _users = users_db.get_data(db=db)
        for i in _users:
            if i.id == request_data.user_id:
                print(i.id)
            else:
                _res = cloud_resource_db.get_filter(db=db, filters={'user_id': i.id})
                new_ram = new_ram + _res.mem
                new_cpu = new_cpu + _res.cpu
                new_disk += _res.volume

    except Exception as e:
        print(e)
    total_data = {'available_ram': int(total_ram / 1024) - new_ram, 'available_cpu': total_cpu - new_cpu, "available_disk": total_disk - new_disk}
    if int(total_ram / 1024) - new_ram < 0:
        total_data['available_ram'] = 0
    if total_cpu - new_cpu < 0:
        total_data['available_cpu'] = 0
    if total_disk - new_disk < 0:
        total_data['available_disk'] = 0
    print(total_data)
    return respon_2000(data=total_data)
