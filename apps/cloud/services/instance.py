import time
import json
from fastapi.encoders import jsonable_encoder
from apps.common.depends import insert_log
from ..devices.openstack import openstack_instance_services
from ..cruds.instance import instance_db, volume_db
from ..cruds.cloud import cloud_db


class CloudServices:
    @staticmethod
    def create(cloud_obj, request_data, db, user, request):
        if cloud_obj.type == "openstack":
            _instance = openstack_instance_services.create(cloud_obj, request_data, db, user, request)

    @staticmethod
    def delete(request_data, db, user, request):
        for uuid in request_data.ids:
            _instance = instance_db.get(db=db, id=int(uuid))
            cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
            insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机删除'})
            if cloud_obj.type == "openstack":
                instance_db.update_one(db=db, db_obj=_instance, obj_in={"status": 'DELETING'})
                openstack_instance_services.delete(cloud_obj, _instance, db)

    @staticmethod
    def update_name(request_data, db, user, request):
        _instance = instance_db.get(db=db, id=request_data.id)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机更新'})
        if request_data.name:
            openstack_instance_services.update_name(cloud_obj, request_data.name, _instance.instance_uuid)
            data = instance_db.update_one(db=db, obj_in=request_data, db_obj=_instance)

    @staticmethod
    def os_start(cloud_obj, _instance, db):
        if cloud_obj.type == "openstack":
            openstack_instance_services.os_start(cloud_obj, _instance, db)

    @staticmethod
    def os_shutdown(cloud_obj, _instance, db):
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': "STOPING"})
        if cloud_obj.type == "openstack":
            openstack_instance_services.os_shutdown(cloud_obj, _instance, db)

    @staticmethod
    def os_soft_reboot(request_data, db, user, request):
        for i in request_data.ids:
            _instance = instance_db.get(db=db, id=i)
            cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
            insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机软重启'})
            if cloud_obj.type == "openstack":
                openstack_instance_services.os_soft_reboot(cloud_obj, _instance, db)

    @staticmethod
    def os_hard_reboot(request_data, db, user, request):
        for i in request_data.ids:
            _instance = instance_db.get(db=db, id=i)
            cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
            insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机硬重启'})
            if cloud_obj.type == "openstack":
                openstack_instance_services.os_hard_reboot(cloud_obj, _instance, db)

    @staticmethod
    def create_snapshot(request_data, db, user, request, background_tasks):
        _instance = instance_db.get(db=db, id=request_data.id)
        instance_data = jsonable_encoder(_instance)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机创建快照'})
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'task_state': "image_uploading"})
        if cloud_obj.type == "openstack":
            openstack_instance_services.snapshot_add(cloud_obj, background_tasks, instance_data, db, request_data.snapshot_name, user)

    @staticmethod
    def resize(cloud_obj, _instance, db, flavor_uuid):
        if cloud_obj.type == "openstack":
            openstack_instance_services.resize(cloud_obj, _instance, db, flavor_uuid)
            instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'RESIZE', 'flavor_id': flavor_uuid})

    @staticmethod
    def rebuild(request_data, db, user, request):
        _instance = instance_db.get(db=db, id=request_data.id)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '实例重置'})
        if cloud_obj.type == "openstack":
            openstack_instance_services.resize(cloud_obj, _instance, db, request_data.image_uuid)
        instance_db.update_one(db=db, db_obj=_instance, obj_in={'status': 'REBUILD'})

    @staticmethod
    def novnc(request_data, db, user, request):
        data = {"code": 5000}
        _instance = instance_db.get(db=db, id=request_data.id)
        cloud_obj = cloud_db.get(db=db, id=_instance.cloud_id)
        insert_log(request, user, {'type': '云主机管理', 'instance': _instance.instance_uuid, 'message': '云主机vnc连接'})
        if cloud_obj.type == "openstack":
            ret = openstack_instance_services.novnc(cloud_obj, _instance)
            if ret.status_code == 200:
                data['code'] = 2000
                data['data'] = ret
        return data


cloud_instance_service = CloudServices()
