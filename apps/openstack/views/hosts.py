# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  hosts.py
@time   :  2023/8/14  10:48
@version:  1.0
@Desc   :  None
"""
import os, json
from fastapi import APIRouter, Depends, HTTPException
from db.database import get_db
from utils.response import respon_200, respon_2000
from ..crud import host_db
from ..schemas import PageList, DataInfo, DataDelete, OpenstackHostCreate, OpenstackHostUpdate
from apps.common.depends import check_permission, get_active_user, insert_log
from libs.sshclient import ssh_execute_command
from libs.ansible import ansible_host

host_router = APIRouter(tags=['host'])


# host_router
@host_router.post("/host/list", dependencies=[Depends(check_permission(["vms:host:list"]))], summary="主机列表")
async def host_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = host_db.get_list(db=db, page=request_data.page, size=request_data.size, sort='-id')
    return respon_200(data=data)


@host_router.post("/host/add", dependencies=[Depends(check_permission(["vms:host:add"]))], summary="主机添加")
async def host_add(request_data: OpenstackHostCreate, db=Depends(get_db), _user=Depends(get_active_user)):
    request_data.user_id = _user.id
    request_data.status = 'ready'
    host_obj = host_db.get_filter(db=db, filters={'name': request_data.name})
    if host_obj:
        return respon_2000(data='', code=41012, msg='主机名称已存在')
    hostname_cmd = f"hostnamectl set-hostname {request_data.name}"
    out, msg, status = ssh_execute_command(hostname=request_data.host_ip, username=request_data.os_user, password=request_data.os_password, command=hostname_cmd, port=22)
    if status == 0:
        request_data.status = 'ready'
    else:
        return respon_2000(data='', code=41012, msg='主机连接异常,请检查IP地址,用户和密码')
    export_data = [
        {
            "targets": [f"{request_data.host_ip}:8100"],
            "labels": {
                "ip": request_data.host_ip,
                "job": "kvm_exporter"
            }
        },
        {
            "targets": [f"{request_data.host_ip}:9100"],
            "labels": {
                "ip": request_data.host_ip,
                "job": "node_exporter"
            }
        }
    ]
    with open(f'/opt/software/data/prometheus/targets/{request_data.name}.json', 'w') as file:
        json.dump(export_data, file)
    os.system('docker restart hyt_prometheus')
    data = host_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@host_router.post("/host/delete", dependencies=[Depends(check_permission(["vms:host:delete"]))], summary="主机删除")
async def host_delete(request_data: DataDelete, db=Depends(get_db), _user=Depends(get_active_user)):
    for i in request_data.ids:
        data = host_db.remove(db=db, id=int(i))
    return respon_200(data="data")


@host_router.post("/host/info", dependencies=[Depends(check_permission(["vms:host:info"]))], summary="主机详情")
async def host_inf(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    data = host_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@host_router.post("/host/update", dependencies=[Depends(check_permission(["vms:host:update"]))], summary="主机更新")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    hostname_cmd = f"hostnamectl set-hostname {host_obj.name}"
    ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command=hostname_cmd, port=22)
    data = host_db.update_one(db=db, db_obj=host_obj, obj_in=request_data)
    return respon_200(data=data)


@host_router.post("/host/test", dependencies=[Depends(check_permission(["vms:host:check"]))], summary="主机测试")
async def host_test(request_data: DataInfo, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get_info(db=db, id=request_data.id)
    out, msg, status = ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command='ls', port=22)
    if status == 0:
        if host_obj.status not in ['enabled', 'disabled']:
            host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'ready'})
        return respon_200(data=host_obj, msg='检查完成')
    else:
        host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'error'})
        return respon_200(data=host_obj, code=5001, msg=msg)


@host_router.post("/host/reboot", dependencies=[Depends(check_permission(["vms:host:reboot"]))], summary="主机重启")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    out, msg, status = ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command='ls', port=22)
    if status != 0:
        host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'error'})
        return respon_200(data=host_obj, code=5001, msg=msg)
    ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command='reboot',
                        port=22)
    return respon_200(data='data')


@host_router.post("/host/shutdown", dependencies=[Depends(check_permission(["vms:host:shutdown"]))], summary="主机关机")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    out, msg, status = ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command='ls', port=22)
    if status != 0:
        host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'error'})
        return respon_200(data=host_obj, code=5001, msg=msg)
    ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command='shutdown -h now',
                        port=22)
    return respon_200(data='data')


@host_router.post("/host/install", dependencies=[Depends(check_permission(["vms:host:install"]))], summary="主机安装")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    hostname_cmd = f"hostnamectl set-hostname {host_obj.name}"
    out, msg, status = ssh_execute_command(hostname=host_obj.host_ip, username=host_obj.os_user, password=host_obj.os_password, command=hostname_cmd, port=22)
    if status != 0:
        host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'error'})
        return respon_200(data=host_obj, code=5001, msg=msg)
    host = {
        "ip": host_obj.host_ip,
        "ansible_ssh_user": host_obj.os_user,
        "ansible_ssh_pass": host_obj.os_password,
        "ansible_ssh_port": 22
    }
    ansible_host(host=host, group='compute', sources='/opt/software/oma/install/kolla/multinode')
    install_cmd = 'cd /opt/software/oma/install/kolla && bash /opt/software/oma/install/kolla/openstack_one_install.sh nova_install >> /opt/software/oma/install/kolla/install.log 2>&1 &'
    # vg_cmd = 'cd /opt/software/oma/install/kolla && ansible-playbook -i /opt/software/oma/install/kolla/multinode /opt/software/oma/install/kolla/scripts/vg_create.yml >> /opt/software/oma/install/kolla/install.log 2>&1 &'
    os.system(install_cmd)
    host_db.update_one(db=db, db_obj=host_obj, obj_in={'status': 'installing'})
    return respon_200(data='data')


@host_router.post("/host/activate", dependencies=[Depends(check_permission(["vms:host:active"]))], summary="主机激活")
async def host_update(request_data: OpenstackHostUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    host_obj = host_db.get(db=db, id=request_data.id)
    return respon_200(data='data')
