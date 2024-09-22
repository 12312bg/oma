#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   routes.py
@Time    :   2023/06/09 15:20:00
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''
from rich import print
import os, time
from fastapi import APIRouter, Depends, HTTPException, UploadFile
from db.database import get_db
from utils.response import respon_200, respon_2000
from apps.common.schemas import ResultModel
from apps.common.depends_user import user_init
from .crud import users_db, menu_db, permission_db, role_db,group_db
from apps.cloud.cruds.cloud import cloud_resource_db
from .models import Role, Menu, Permission
from .schemas import PageList, DataId, UserList, UserCreate, UserDelete, UserInfo, UserUpdate, RoleCreate, RoleUpdate, \
    RoleDel, RoleInfo, MenuDel, MenuCreate, MenuUpdate, MenuInfo, \
    PermissionCreate, UserOut, UserRest, PermissionUpdate
from utils.exception import ExceptionStatus
from apps.common.depends import get_active_user, check_permission
from fastapi.encoders import jsonable_encoder
from core.config import settings
from utils.tools import generate_tree_menu, build_tree, find_children, get_all_layer_ids, find_data_above_id
from apps.common.depends import get_verify_license

user_router = APIRouter(tags=['users'])
role_router = APIRouter(tags=['roles'])
menu_router = APIRouter(tags=['menus'])
permission_router = APIRouter(tags=['permissions'])
group_router = APIRouter(tags=['group'])


@user_router.post("/user/list", dependencies=[Depends(check_permission(["rbac:user:list"]))], summary="用户列表==rbac:user:list")
async def user_list(request_data: UserList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = {'count': 0, 'dataList': []}
    user_data = users_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in user_data['dataList']:
        i.disabled = False
        if i.id == _user.id or i.is_superman:
            i.disabled = True
        _resource = cloud_resource_db.get_filter(db=db, filters={'user_id': i.id})
        if _resource:
            i.resource = jsonable_encoder(_resource)
        else:
            i.resource = {}
        roles = [r.id for r in i.user_roles]
        roles_names = [r.name for r in i.user_roles]
        i = i.to_dict()
        i['user_roles'] = roles
        i['role_names'] = roles_names

        data['dataList'].append(i)

    data['count'] = user_data['count']
    return respon_2000(data=data)


@user_router.post("/user/add", dependencies=[Depends(check_permission(["rbac:user:add"]))], summary="用户添加==rbac:user:add")
async def user_add(request_data: UserCreate, db=Depends(get_db)):
    user = users_db.create(db=db, user_data=request_data)
    for i in request_data.user_roles:
        _role = role_db.get_one(db=db, id=int(i))
        user.user_roles.append(_role)
    db.commit()
    user_init(db=db, user=user)
    return respon_200(data='')


@user_router.post("/user/delete", dependencies=[Depends(check_permission(["rbac:user:delete"]))], summary="用户删除==rbac:user:delete")
async def user_delete(request_data: UserDelete, db=Depends(get_db)):
    for i in request_data.ids:
        data = users_db.remove(db=db, id=int(i))
    return respon_2000(data='')


@user_router.post("/user/info", dependencies=[Depends(check_permission(["rbac:user:info"]))], summary="用户详情==rbac:user:info", response_model=ResultModel[UserOut])
async def user_inf(request_data: UserInfo, db=Depends(get_db)):
    _user = users_db.get(db=db, id=request_data.id)
    _user.user_avatar = settings.API_STR + f'/avatar/{_user.id}/{_user.user_avatar}'
    roles = []
    for role in _user.user_roles:
        roles.append(role.name)
    data = _user.to_dict()
    data['user_roles'] = roles
    return respon_200(data=data)


@user_router.post("/user/update", dependencies=[Depends(check_permission(["rbac:user:update"]))], summary="用户更新==rbac:user:update")
async def user_update(request_data: UserUpdate, db=Depends(get_db)):
    user_roles = request_data.user_roles
    delattr(request_data, 'user_roles')
    _user = users_db.get(db=db, id=request_data.id)
    data = users_db.update(db=db, db_obj=_user, obj_in=request_data)
    role_list = db.query(Role).filter(Role.id.in_(user_roles)).all()
    _user.user_roles = role_list
    db.commit()
    return respon_200(data=data)


@user_router.post("/user/reset", dependencies=[Depends(check_permission(["rbac:user:resetpwd"]))], summary="用户重置密码==rbac:user:resetpwd")
async def user_update(request_data: UserRest, db=Depends(get_db)):
    print(jsonable_encoder(request_data))
    _user = users_db.get(db=db, id=request_data.id)
    data = users_db.reset_password(db=db, db_obj=_user, obj_in={'new_password': request_data.user_password})
    return respon_200(data=data)


@user_router.post("/user/auth/resetpw", summary="个人中心修改密码")
async def user_info_reset(request_data: UserRest, db=Depends(get_db), _user=Depends(get_active_user)):
    if users_db.authenticate(db=db, user_name=_user.user_name, user_password=request_data.old_password):
        data = users_db.reset_password(db=db, db_obj=_user, obj_in=request_data)
    else:
        raise HTTPException(status_code=ExceptionStatus.CODE_4005_USER.get('code'),
                            detail=ExceptionStatus.CODE_4005_USER.get('msg'))
    return respon_200(data=data)


@user_router.post("/user/auth/update", summary="个人中心修改")
async def user_info_reset(request_data: UserUpdate, db=Depends(get_db), _user=Depends(get_active_user)):
    users_db.update_one(db=db, db_obj=_user, obj_in=request_data)
    return respon_200(data='')


@user_router.post("/user/auth/info", summary="个人中心用户详情")
async def user_info(_user=Depends(get_active_user), db=Depends(get_db)):
    roles = []
    permissions = []
    if _user.user_name == "admin":
        role_obj = role_db.get_list(db=db, page=0)
        roles = [r.name for r in role_obj['dataList']]
        permissions_obj = permission_db.get_list(db=db, page=0)
        permissions = [p.identification for p in permissions_obj['dataList']]
    else:
        for role in _user.user_roles:
            roles.append(role.name)
            for menu in role.role_menus:
                menu_permissions = menu.menu_permissions
                for permission in menu_permissions:
                    permissions.append(permission.identification)
    delattr(_user, 'user_roles')
    delattr(_user, 'user_password')
    delattr(_user, 'user_salt')
    _user.user_avatar = settings.API_STR + '/static/avatar/' + _user.user_avatar
    data = {"roles": list(set(roles)), "permissions": list(set(permissions)), 'user_info': jsonable_encoder(_user)}
    return respon_200(data=data)


@user_router.post("/user/info/upload/avatar", summary="个人中心用户上传头像")
async def upload_avatar(file: UploadFile, db=Depends(get_db), _user=Depends(get_active_user)):
    filename = file.filename
    extension = filename.split(".")[-1]
    file_path = os.path.join(settings.AVATAE_PATH, str(_user.id), f"avatar.{extension}")
    cont = await file.read()
    with open(file_path, 'wb') as f:
        f.write(cont)
    return respon_200(data='')


# role
@role_router.post("/role/list", dependencies=[Depends(check_permission(["rbac:role:list"]))], summary="角色列表==rbac:role:list")
async def role_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    data = role_db.get_list(db=db, page=request_data.page, size=request_data.size)

    for i in data['dataList']:
        permission_menus_ids = []
        permission_menus_names = []
        i.disabled = False
        if i.id == _user.id or i.role_key == "superman":
            i.disabled = True
        for m in i.role_menus:
            if m.type == 2:
                permission_menus_ids.append(m.id)
                permission_menus_names.append(m.title)
        i.role_menus_ids = permission_menus_ids
        i.role_menus_names = permission_menus_names
    return respon_200(data=data)


@role_router.post("/role/auth", summary="角色列表==rbac:role:list")
async def role_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    role_ids = [i.id for i in _user.user_roles]
    data = role_db.get_list(db=db, page=request_data.page, size=request_data.size)
    for i in data['dataList']:
        i.disable = True
        if i.id in role_ids:
            i.disable = False
        if _user.is_superman or 'superman' in _user.role_keys:
            i.disable = False

    return respon_200(data=data)


@role_router.post("/role/add", dependencies=[Depends(check_permission(["rbac:role:add"]))], summary="角色添加==rbac:role:add")
async def role_add(request_data: RoleCreate, db=Depends(get_db)):
    menu_all = menu_db.get_list(db=db, page=0)
    menu_all_data = jsonable_encoder(menu_all['dataList'])
    menus_ids = request_data.role_menus_ids
    for i in list(request_data.role_menus_ids):
        menus_ids = menus_ids + find_data_above_id(menu_all_data, i)
    if menus_ids:
        menus_ids = list(set(menus_ids))

    _role = role_db.create_one(db=db, obj_in=request_data)
    for i in menus_ids:
        _menu = menu_db.get_one(db=db, id=int(i))
        _role.role_menus.append(_menu)
    db.commit()
    return respon_200(data=_role)


@role_router.post("/role/delete", dependencies=[Depends(check_permission(["rbac:role:delete"]))], summary="角色删除==rbac:role:delete")
async def role_delete(request_data: RoleDel, db=Depends(get_db)):
    print(jsonable_encoder(request_data))
    data = role_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@role_router.post("/role/info", dependencies=[Depends(check_permission(["rbac:role:info"]))], summary="角色详情==rbac:role:info")
async def role_inf(request_data: RoleInfo, db=Depends(get_db)):
    data = role_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@role_router.post("/role/update", dependencies=[Depends(check_permission(["rbac:role:update"]))], summary="角色更新==rbac:role:update")
async def user_update(request_data: RoleUpdate, db=Depends(get_db)):
    menu_all = menu_db.get_list(db=db, page=0)
    menu_all_data = jsonable_encoder(menu_all['dataList'])
    menus_ids = request_data.role_menus_ids
    for i in list(request_data.role_menus_ids):
        menus_ids = menus_ids + find_data_above_id(menu_all_data, i)
    if menus_ids:
        menus_ids = list(set(menus_ids))
    print(menus_ids)
    _role = role_db.get(db=db, id=request_data.id)
    data = role_db.update_one(db=db, db_obj=_role, obj_in=request_data)
    menus_obj = db.query(Menu).filter(Menu.id.in_(menus_ids)).all()
    _role.role_menus = menus_obj
    db.commit()
    return respon_200(data=data)


# menu
@menu_router.post("/menu/list", dependencies=[Depends(check_permission(["rbac:menu:list"]))], summary="菜单列表==rbac:menu:list")
async def menu_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    menus = []
    print(time.time())
    all_permission = permission_db.get_list(db=db, page=0)
    menus_obj = menu_db.get_list(db=db, page=0)
    for i in menus_obj['dataList']:
        # print(jsonable_encoder(i))
        permissions_ids = []
        menu_permissions_names = []
        menu_permissions_title = []
        for ii in i.menu_permissions:
            permissions_ids.append(ii.id)
            menu_permissions_names.append(ii.identification)
            menu_permissions_title.append(ii.name)
        i.menu_permissions_names = menu_permissions_names
        i.menu_permissions_ids = permissions_ids
        i.menu_permissions_title = menu_permissions_title
        menus.append(jsonable_encoder(i))
    print(time.time())
    role_obj = role_db.get_list(db=db, page=0)
    roles = [r.name for r in role_obj['dataList']]
    print(time.time())
    permissions_obj = permission_db.get_list(db=db, page=0)
    print(time.time())
    permissions = [p.identification for p in permissions_obj['dataList']]
    menus = generate_tree_menu(menus, menu_type=2)
    print(time.time())
    data = {'menus': menus, "roles": list(set(roles)), "permissions": list(set(permissions))}
    return respon_200(data=data)


@menu_router.post("/menu/auth/list", summary="菜单列表")
async def menu_auth_list(request_data: PageList, db=Depends(get_db), _user=Depends(get_active_user)):
    menus = []
    roles = []
    permissions = []
    if not get_verify_license():
        data = {'menus': menus, "roles": roles, "permissions": permissions}
        return respon_2000(data=data, msg="无效的许可证,请联系管理员", code=4108)
    all_permission = permission_db.get_list(db=db, page=0)
    if _user.is_superman:
        menus_obj = menu_db.get_list(db=db, page=0)
        for i in menus_obj['dataList']:
            permissions_ids = []
            for ii in i.menu_permissions:
                layer_id = get_all_layer_ids(jsonable_encoder(all_permission['dataList']), ii.pid)
                layer_id.append(ii.id)
                permissions_ids.append(layer_id)
            i.menu_permissions_names = [p.identification for p in i.menu_permissions]
            i.menu_permissions_ids = permissions_ids
            menus.append(jsonable_encoder(i))
        role_obj = role_db.get_list(db=db, page=0)
        roles = [r.name for r in role_obj['dataList']]
        permissions_obj = permission_db.get_list(db=db, page=0)
        permissions = [p.identification for p in permissions_obj['dataList']]
    else:
        menus_dict = {}
        for role in _user.user_roles:
            roles.append(role.name)
            for menu in role.role_menus:
                menu_permissions = menu.menu_permissions
                for permission in menu_permissions:
                    permissions.append(permission.identification)
                menu.menu_permissions = menu_permissions
                menus_dict[str(menu.id)] = jsonable_encoder(menu)
        menus = list(menus_dict.values())
    menus = generate_tree_menu(menus)
    data = {'menus': menus, "roles": list(set(roles)), "permissions": list(set(permissions))}
    return respon_200(data=data)


@menu_router.post("/menu/add", dependencies=[Depends(check_permission(["rbac:menu:add"]))], summary="菜单权限添加==rbac:menu:add")
async def menu_add(request_data: MenuCreate, db=Depends(get_db)):
    menu_permissions_ids = request_data.menu_permissions_ids
    delattr(request_data, "menu_permissions")
    # delattr(request_data, "menu_permissions_ids")
    _menu = menu_db.create_one(db=db, obj_in=request_data)
    for i in menu_permissions_ids:
        print(i)
        _permission = permission_db.get_one(db=db, id=int(i))
        _menu.menu_permissions.append(_permission)
    db.commit()
    return respon_200(data=_menu)


@menu_router.post("/menu/delete", dependencies=[Depends(check_permission(["rbac:menu:delete"]))], summary="菜单删除==rbac:menu:delete")
async def menu_delete(request_data: MenuDel, db=Depends(get_db)):
    data = menu_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@menu_router.post("/menu/info", dependencies=[Depends(check_permission(["rbac:menu:info"]))], summary="菜单详情==rbac:menu:info")
async def menu_info(request_data: MenuInfo, db=Depends(get_db)):
    data = menu_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@menu_router.post("/menu/update", dependencies=[Depends(check_permission(["rbac:menu:update"]))], summary="菜单更新==rbac:menu:update")
async def menu_update(request_data: MenuUpdate, db=Depends(get_db)):
    permission_ids = request_data.menu_permissions_ids
    delattr(request_data, "menu_permissions")
    _menu = menu_db.get(db=db, id=request_data.id)
    data = menu_db.update_one(db=db, db_obj=_menu, obj_in=request_data)
    _menu.menu_permissions = db.query(Permission).filter(Permission.id.in_(permission_ids)).all()
    db.commit()
    return respon_200(data='data')


# permission
@permission_router.post("/permission/list", dependencies=[Depends(check_permission(["rbac:permission:list"]))], summary="权限列表==rbac:permission:list")
async def permission_list(request_data: PageList, db=Depends(get_db)):
    data = permission_db.get_list(db=db, page=request_data.page, size=request_data.size)
    menus = build_tree(jsonable_encoder(data['dataList']))
    data['dataList'] = menus
    return respon_200(data=data)


@permission_router.post("/permission/add", dependencies=[Depends(check_permission(["rbac:permission:add"]))], summary="权限添加==rbac:permission:add")
async def permission_add(request_data: PermissionCreate, db=Depends(get_db)):
    data = permission_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@permission_router.post("/permission/delete", dependencies=[Depends(check_permission(["rbac:permission:delete"]))], summary="权限删除==rbac:permission:delete")
async def permission_delete(request_data: DataId, db=Depends(get_db)):
    all_data = permission_db.get_list(db=db, page=0)
    for i in find_children(request_data.id, jsonable_encoder(all_data['dataList'])):
        permission_db.remove(db=db, id=i['id'])
    data = permission_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@permission_router.post("/permission/info", dependencies=[Depends(check_permission(["rbac:permission:info"]))], summary="权限详情==rbac:permission:info")
async def permission_inf(request_data: MenuInfo, db=Depends(get_db)):
    data = permission_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@permission_router.post("/permission/update", dependencies=[Depends(check_permission(["rbac:permission:update"]))], summary="权限更新==rbac:permission:update")
async def permission_update(request_data: PermissionUpdate, db=Depends(get_db)):
    permission_obj = permission_db.get(db=db, id=request_data.id)
    data = permission_db.update_one(db=db, db_obj=permission_obj, obj_in=request_data)
    return respon_200(data=data)


# group
@group_router.post("/group/list", dependencies=[Depends(check_permission(["rbac:group:list"]))], summary="组列表==rbac:group:list")
async def group_list(request_data: PageList, db=Depends(get_db)):
    data = group_db.get_list(db=db, page=request_data.page, size=request_data.size)
    menus = build_tree(jsonable_encoder(data['dataList']))
    data['dataList'] = menus
    return respon_200(data=data)


@group_router.post("/group/add", dependencies=[Depends(check_permission(["rbac:group:add"]))], summary="组添加==rbac:group:add")
async def group_add(request_data: PermissionCreate, db=Depends(get_db)):
    data = group_db.create_one(db=db, obj_in=request_data)
    return respon_200(data=data)


@group_router.post("/group/delete", dependencies=[Depends(check_permission(["rbac:group:delete"]))], summary="组删除==rbac:group:delete")
async def group_delete(request_data: DataId, db=Depends(get_db)):
    all_data = group_db.get_list(db=db, page=0)
    for i in find_children(request_data.id, jsonable_encoder(all_data['dataList'])):
        permission_db.remove(db=db, id=i['id'])
    data = permission_db.remove(db=db, id=request_data.id)
    return respon_200(data=data)


@group_router.post("/group/info", dependencies=[Depends(check_permission(["rbac:group:info"]))], summary="组详情==rbac:group:info")
async def group_inf(request_data: MenuInfo, db=Depends(get_db)):
    data = group_db.get_info(db=db, id=request_data.id)
    return respon_200(data=data)


@group_router.post("/group/update", dependencies=[Depends(check_permission(["rbac:group:update"]))], summary="组更新==rbac:group:update")
async def group_update(request_data: PermissionUpdate, db=Depends(get_db)):
    permission_obj = group_db.get(db=db, id=request_data.id)
    data = permission_db.update_one(db=db, db_obj=permission_obj, obj_in=request_data)
    return respon_200(data=data)
