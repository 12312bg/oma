import time
from fastapi.encoders import jsonable_encoder
from apps.common.depends import insert_log
from utils.tools import run_in_background
from apps.cloud.cruds.instance import volume_db, snapshots_db
from apps.cloud.cruds.cloud import cloud_db
from ..openstakapis import get_openstacksdk
from ..active.volume import volume_actives
from .active_wait import wait_volume_status


class OpenstackVolume:
    @staticmethod
    def create(cloud, request_data, db, user):
        opensdk = get_openstacksdk(cloud)
        for v in request_data.dataDisk:
            # "volume_type": 'ceph'
            vol = {
                "name": v.get('volume_name'),
                "size": v.get('size')
            }
            volume = volume_actives.add(opensdk, **vol)
            request_data.user_id = user.id
            request_data.volume_uuid = volume.id
            request_data.volume_name = v.get('volume_name')
            request_data.size = v.get('size')
            request_data.create_time = int(time.time())
            request_data.update_time = int(time.time())
            db_obj = volume_db.create_one(db=db, obj_in=request_data)
            background_thread = run_in_background(wait_volume_status, args=(opensdk, volume, db, jsonable_encoder(db_obj), 'available', 'add'))
        opensdk.close()

    @staticmethod
    def delete(db, request_data):
        data = {"data": '', "code": 2000, "msg": ''}
        for id in request_data.ids:
            _volume = volume_db.get(db=db, id=int(id))
            cloud_obj = cloud_db.get(db=db, id=_volume.cloud_id)
            opensdk = get_openstacksdk(cloud_obj)
            if volume_actives.get_one(opensdk, _volume.volume_uuid) is None:
                volume_db.remove(db=db, id=int(id))
                continue
            if _volume.status == 'in-use':
                data['code'] = 4044
                data['msg'] = '卷正在使用中无法删除'
                continue
            if snapshots_db.get_filter(db=db, filters={'volume_uuid': _volume.volume_uuid}):
                data['code'] = 4041
                data['msg'] = '卷有快照无法删除'
                continue
            volume_db.update_one(db=db, db_obj=_volume, obj_in={'status': 'deleting'})
            if _volume.volume_uuid:
                o_vol = volume_actives.get_one(opensdk, _volume.volume_uuid)
                if o_vol:
                    volume_db.remove(db=db, id=int(id))
                    volume_actives.delete(opensdk, _volume.volume_uuid)
                    run_in_background(wait_volume_status, args=(opensdk, _volume.volume_uuid, db, jsonable_encoder(_volume), 'deleted', 'delete'))
                else:
                    volume_db.remove(db=db, id=int(id))
            else:
                volume_db.remove(db=db, id=int(id))
            opensdk.close()

    @staticmethod
    def attachment(cloud, db, volume_uuid, instance_uuid):
        opensdk = get_openstacksdk(cloud)
        db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
        volume_actives.create_attachment(opensdk, instance_uuid=instance_uuid, volume_uuid=volume_uuid)
        db_obj = volume_db.update_one(db=db, obj_in={'status': 'reserved'}, db_obj=db_vol)
        run_in_background(wait_volume_status, args=(opensdk, volume_uuid, db, jsonable_encoder(db_obj), 'in-use'))
        opensdk.close()

    @staticmethod
    def detach(cloud, db, _volume, request_data):
        opensdk = get_openstacksdk(cloud)
        volume_actives.delete_attachment(
            opensdk,
            volume=request_data.volume_uuid,
            server=request_data.instance_uuid
        )
        run_in_background(wait_volume_status, args=(opensdk, _volume.volume_uuid, db, _volume, 'available'))
        opensdk.close()

    @staticmethod
    def resize(cloud, db, _volume, request_data):
        opensdk = get_openstacksdk(cloud)
        volume_uuid = request_data.volume_uuid
        db_vol = volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
        volume = volume_actives.resize(opensdk, volume_uuid=volume_uuid, size=request_data.new_size)
        volume_db.update_one(db=db, db_obj=db_vol, obj_in={'size': request_data.new_size})
        run_in_background(wait_volume_status, args=(opensdk, volume, db, db_vol, 'available'))
        opensdk.close()

    @staticmethod
    def snapshot_add(cloud, db, _volume, request_data):
        opensdk = get_openstacksdk(cloud)
        volume_uuid = request_data.volume_uuid
        volume_db.get_filter(db=db, filters={"volume_uuid": volume_uuid})
        volume_actives.create_snapshot(opensdk, volume_uuid=volume_uuid, snapshot_name=request_data.snapshot_name)
        opensdk.close()

    @staticmethod
    def update(cloud, db, _volume, request_data):
        opensdk = get_openstacksdk(cloud)
        for i in request_data.dataDisk:
            volume_obj = volume_db.get(db=db, id=i['uniqueId'])
            volume_actives.renma(opensdk, volume_uuid=volume_obj.volume_uuid, name=i['volume_name'])
            data = volume_db.update_one(db=db, db_obj=volume_obj, obj_in={'volume_name': i['volume_name']})
        opensdk.close()


openstack_volume_service = OpenstackVolume()
