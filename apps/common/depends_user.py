from apps.openstack.crud import resource_db
from apps.openstack.active.active import delete_all_openstack
from utils.tools import random_str, run_in_background

def user_openstack(db, opensdk, user_id):
    """删除用户删除openstack资源"""
    # delete_all_openstack(db, opensdk, user_id)
    run_in_background(delete_all_openstack, args=(db, opensdk, user_id))
    return ''


def user_init(db, user):
    """用户创建初始化"""
    resource_db.create_one(db=db, obj_in={'user_id': user.id, 'cpu': 0, 'mem': 0, 'volume': 1, 'volume_number': 1, 'create_time': int(time.time())})
    return ''
