import time
from apps.cloud.cruds.cloud import cloud_resource_db


# from apps.cloud.devices.active.active import delete_all_openstack
# from utils.tools import random_str, run_in_background
# from apps.openstack.openstakapis import get_openstacksdk
# from apps.openstack.active.active_wait import wait_delete_all_openstack
#
#
# def user_openstack_delete(db, user_id):
#     """删除用户删除openstack资源"""
#     opensdk = get_openstacksdk(db=db,ret=True)
#     if opensdk:
#         run_in_background(wait_delete_all_openstack, args=(opensdk, user_id))
#         res = resource_db.get_filter(db=db, filters={'user_id': user_id})
#         if res:
#             resource_db.remove(db=db, id=res.id)
#     return ''
#
#
def user_init(db, user):
    """用户创建初始化"""
    cloud_resource_db.create_one(db=db, obj_in={'user_id': user.id, 'cpu': 0, 'mem': 0, 'volume': 1, 'volume_number': 1, 'create_time': int(time.time())})
    return ''
