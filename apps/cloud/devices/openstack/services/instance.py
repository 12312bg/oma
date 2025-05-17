import base64
import time
import json
from fastapi.encoders import jsonable_encoder
from utils.tools import run_in_background
from apps.cloud.cruds.instance import instance_db, volume_db, image_db
from apps.common.depends import insert_log
from ..openstakapis import get_openstacksdk, OpenstackApis
from ..services.active_wait import wait_instance_create, wait_instance_status
from ..active.instance import instance_active
from ..active.snapshot import snapshot_active
from ..rsync.snapshots import snapshot_sync
from .depends import check_flavor
from utils.tools import random_str


class OpenstackService:
    @staticmethod
    def create(cloud_obj, request_data, db, user, request):
        opensdk: OpenstackApis | None = get_openstacksdk(cloud_obj=cloud_obj)
        base_setting = request_data['basic_setting']
        net_setting = request_data['net_setting']
        system_setting = request_data['system_setting']
        data_disk = base_setting['data_disk']
        if base_setting['is_custom']:
            flavor_data = base_setting['custom_flavor']
            flavor_uuid = check_flavor(cloud_obj, flavor_data, db, user.id)
        else:
            flavor_data = {'ram': base_setting['flavor_info']['ram'], 'vcpus': base_setting['flavor_info']['vcpus'],
                           'disk': base_setting['flavor_info']['disk']}
            flavor_uuid = check_flavor(cloud_obj, flavor_data, db, user.id, base_setting['flavor_info']['flavor_uuid'])
        # 网络
        networks_ids = [{"uuid": net_setting['net_info']['net_uuid']}]
        # 镜像
        image_uuid = base_setting['image_info']['image_uuid']
        # base
        if system_setting.get('os_user'):
            str_pwd = system_setting.get('os_pwd')
        else:
            str_pwd = random_str(12)
        user_data = "#cloud-config\npassword: {0}\nchpasswd: {{ expire: False }}\n".format(str_pwd)
        b64_user_data = base64.b64encode(user_data.encode('utf-8')).decode('utf-8')

        for index, i in enumerate(system_setting['host_list']):
            vm_query = {
                "name": i.get('name', f"cloud{index}"),
                "image_uuid": image_uuid,
                "networks": networks_ids,
                "flavor_uuid": flavor_uuid,
                "user_data": b64_user_data,
                "metadata": {'hostname': i.get('hostname', f"cloud{index}")},
                "block_device_mapping_v2": [{
                    "boot_index": "0",
                    "uuid": image_uuid,
                    "source_type": "image",
                    "volume_size": flavor_data['disk'],
                    "destination_type": "volume",
                    "delete_on_termination": "true",
                    "tag": "disk1",
                }]
            }
            if system_setting['is_customIp']:
                if i.get('ip'):
                    networks = [{"uuid": networks_ids[0]['uuid'], "fixed_ip": i.get('ip')}]
                    vm_query['networks'] = networks

            _instance = opensdk.create_instance(**vm_query)

            request_data['admin_password'] = str_pwd
            request_data['status'] = 'BUILD'
            request_data['ram'] = flavor_data.get('ram')
            request_data['vcpus'] = flavor_data.get('vcpus')
            request_data['instance_uuid'] = _instance.id
            request_data['create_time'] = int(time.time())
            request_data['update_time'] = int(time.time())
            request_data['networks_ids'] = json.dumps([net_id['uuid'] for net_id in networks_ids])
            request_data['name'] = vm_query['name']
            request_data['image_uuid'] = vm_query['image_uuid']
            request_data['user_id'] = user.id
            request_data['cloud_id'] = cloud_obj.id
            data = instance_db.create_one(db=db, obj_in=request_data)
            run_in_background(wait_instance_create, args=(opensdk, _instance, db, jsonable_encoder(data), data_disk, user.id, cloud_obj.id))
            insert_log(request, user, {'type': '云主机管理', 'instance': _instance.id, 'message': '云主机添加'})
        opensdk.close()

    @staticmethod
    def delete(cloud_obj, _instance, db):
        opensdk = get_openstacksdk(cloud_obj=cloud_obj)
        instance_active.delete(opensdk, _instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "DELETED", 'DELETED'))
        volume_ = volume_db.get_list(db=db, page=0, filters={'instance_uuid': int(_instance.id)})
        volume_data = volume_['dataList']
        for v in volume_data:
            if v.is_bootable:
                volume_db.remove(db=db, id=v.id)
        opensdk.close()

    @staticmethod
    def update_name(cloud, name, instance_uuid):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance_active.instance_rename(opensdk, name=name, instance_uuid=instance_uuid)
        opensdk.close()

    @staticmethod
    def os_start(cloud, _instance, db):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_os_start(opensdk, instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
        opensdk.close()

    @staticmethod
    def os_shutdown(cloud, _instance, db):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_os_stop(opensdk, instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "SHUTOFF"))
        opensdk.close()

    @staticmethod
    def os_soft_reboot(cloud, _instance, db):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_os_reboot(opensdk, instance_uuid=_instance.instance_uuid, reboot_type="SOFT")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
        opensdk.close()

    @staticmethod
    def os_hard_reboot(cloud, _instance, db):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_os_reboot(opensdk, instance_uuid=_instance.instance_uuid, reboot_type="HARD")
        run_in_background(wait_instance_status, args=(opensdk, instance, db, jsonable_encoder(_instance), "ACTIVE"))
        opensdk.close()

    @staticmethod
    def create_snapshot(cloud, background_tasks, instance_data, db, snapshot_name, _user):
        background_tasks.add_task(instance_active.snapshot_add, db, instance_data, snapshot_name, _user.id)

    @staticmethod
    def snapshot_add_task(opensdk, db, instance, snapshot_name, user_id):
        image = instance_active.instance_snapshot_create(opensdk, instance_uuid=instance['instance_uuid'], snapshot_name=snapshot_name)
        if image is None:
            print(image)
        else:
            image_data = image.to_dict()
            c_data = {'name': snapshot_name, 'image_uuid': image_data.get('id'), 'image_type': 'snapshot', 'user_id': user_id,
                      'size': int(image.min_disk) * 1024 * 1024 * 1024, 'status': image_data.get('status'), 'hw_boot_menu': 1,
                      'image_soure': 'snapshot', 'visibility': 'private', 'disk_format': image_data.get('disk_format'), 'os_type': image_data.get('os_type'),
                      'os_distro': image_data.get('os_distro'), 'os_version': image_data.get('os_version')}
            image_db.create_one(db=db, obj_in=c_data)
        volume = volume_db.get_list(db=db, page=0, size=0, filters={'instance_uuid': instance.get('instance_uuid'), 'is_bootable': 1})
        time.sleep(5)
        snapshot_list = []
        snapshot_data = []
        for volume in volume['dataList']:
            print(volume.is_bootable)
            snapshot = snapshot_active.get_list(opensdk, volume_id=volume.volume_uuid)
            for ss in snapshot:
                snapshot_list.append(ss)
            for ii in volume.volume_snapshots:
                snapshot_data.append(ii.snapshot_uuid)
        for n in snapshot_list:
            if n.id not in snapshot_data:
                snapshot_sync(n, db, update=False, user_id=user_id)

    def snapshot_add(self, cloud, background_tasks, db, instance_data, snapshot_name, user):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        background_tasks.add_task(self.snapshot_add_task, opensdk, db, instance_data, snapshot_name, user.id)
        opensdk.close()

    @staticmethod
    def resize(cloud, _instance, db, flavor_uuid):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_resize(opensdk, flavor_uuid=flavor_uuid, instance_uuid=_instance.instance_uuid)
        run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "VERIFY_RESIZE"))
        opensdk.close()

    @staticmethod
    def rebuild(cloud, _instance, db, image_uuid):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        instance = instance_active.instance_rebuild(opensdk, instance_uuid=_instance.instance_uuid, image_uuid=image_uuid)
        run_in_background(wait_instance_status, args=(opensdk, _instance.instance_uuid, db, jsonable_encoder(_instance), "ACTIVE"))
        opensdk.close()

    @staticmethod
    def novnc(cloud, _instance):
        opensdk = get_openstacksdk(cloud_obj=cloud)
        params = {
            "os-getVNCConsole": {
                "type": "novnc"
            }
        }
        ret = opensdk.console_url(params=params, uuid=_instance.instance_uuid)
        opensdk.close()
        return ret


openstack_instance_services = OpenstackService()
