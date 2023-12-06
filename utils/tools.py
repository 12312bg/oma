#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
@File    :   tools.py
@Time    :   2023/06/09 11:22:24
@Author  :   lian
@Version :   1.0
@Desc    :   None
'''

import random
import requests
import datetime
import time
import multiprocessing
import threading
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
# from Crypto.Random import get_random_bytes
# import json
from starlette.responses import Response
from core.config import settings
# from core.security import get_cookie_hash
from starlette.requests import Request
from fastapi.encoders import jsonable_encoder


def random_str(num: int):
    """随机数据生成"""
    hh = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    salt = ''
    for i in range(num):
        salt += random.choice(hh)
    return salt


def check_ip(ip):
    url1 = 'http://freeapi.ipip.net/'  # 中国网站
    url1 = url1 + ip
    response = requests.get(url1)
    data = eval(response.text)
    return data


def run_in_background(func, args):
    """封装一个多进程后台运行任务的函数"""
    background_thread = threading.Thread(target=func, args=args)
    background_thread.start()


# 生成RSA密钥对
def generate_key_pair():
    key = RSA.generate(2048)
    private_key = key.export_key()
    public_key = key.publickey().export_key()
    return private_key, public_key


# 加密数据
def encrypt(data, public_key):
    rsa_key = RSA.import_key(public_key)
    cipher_rsa = PKCS1_OAEP.new(rsa_key)
    encrypted_data = cipher_rsa.encrypt(data.encode())
    return encrypted_data


# 解密数据
def decrypt(encrypted_data, private_key):
    rsa_key = RSA.import_key(private_key)
    cipher_rsa = PKCS1_OAEP.new(rsa_key)
    decrypted_data = cipher_rsa.decrypt(encrypted_data)
    return decrypted_data.decode()


# 生成License
def generate_license(data, private_key):
    encrypted_data = encrypt(data, private_key)
    license = encrypted_data.hex()
    return license


def find_data_above_id(data_list, target_id):
    result = []
    for data in data_list:
        if data['id'] == target_id:
            result.append(data['id'])
            if 'pid' in data:
                result.extend(find_data_above_id(data_list, data['pid']))
            break
    return result


def generate_tree_menu(menu_obj_list, level=1, menu_type=0):
    menu_list = menu_obj_list
    menu_dict = {}
    for menu in menu_list:
        menu_dict[menu["id"]] = menu
        menu_dict[menu["id"]]["children"] = []
        menu_dict[menu["id"]]["level"] = level
    menu_list.sort(key=lambda x: x.get("sort", 0))
    tree_menu = []
    for menu in menu_list:
        print(menu["pid"])
        if menu["type"] == 2 and menu_type == 0:
            continue
        if menu["pid"] == 0:
            menu['component'] = '#'
            tree_menu.append(menu)
        else:
            try:
                menu_dict[menu["pid"]]["children"].append(menu)
            except Exception as e:
                print(e)
    print(tree_menu)
    # 对每层的子菜单按照 "sort" 字段进行排序
    for menu in tree_menu:
        sort_children(menu)
    print(tree_menu)
    return tree_menu


def sort_children(menu):
    # 递归排序子菜单
    menu["children"].sort(key=lambda x: x.get("sort", 0))
    for child in menu["children"]:
        sort_children(child)


class IPUtils:
    ip = "127.0.0.1"

    @classmethod
    def get_ip(cls, request: Request):
        if request.client.host:
            cls.ip = request.client.host
        if "X-FORWARDED-FOR" in request.headers:
            cls.ip = request.headers["X-FORWARDED-FOR"]
        if "X-Forwarded-For" in request.headers:
            cls.ip = request.headers["X-Forwarded-For"]
        if "X-REAL-IP" in request.headers:
            cls.ip = request.headers["X-REAL-IP"]
        if "X-Real-IP" in request.headers:
            cls.ip = request.headers["X-Real-IP"]

        return cls.ip


def build_tree(menu_obj_list, level=1):
    menu_list = menu_obj_list
    menu_dict = {}
    for menu in menu_list:
        menu_dict[menu["id"]] = menu
        menu_dict[menu["id"]]["children"] = []
    menu_list.sort(key=lambda x: x.get("sort", 0))
    tree_menu = []
    for menu in menu_list:
        if menu["pid"] == 0:
            tree_menu.append(menu)
        else:
            menu_dict[menu["pid"]]["children"].append(menu)
    return tree_menu


def get_all_layer_ids(data, pid):
    layer_ids = []
    for item in data:
        if item['id'] == pid:
            layer_ids.append(item['id'])
            parent_ids = get_all_layer_ids(data, item['pid'])
            layer_ids.extend(parent_ids)
    return layer_ids


def get_current_time():
    """ 获取当前时间(Asia/Shanghai) """
    timestamp = time.time()  # 获取当前时间戳
    offset = datetime.timezone(datetime.timedelta(hours=8))  # 获取时区偏移量
    shanghai_time = datetime.datetime.fromtimestamp(timestamp, offset)  # 将时间戳转换为时区时间
    return shanghai_time.strftime("%Y-%m-%d %H:%M:%S")  # 格式化时间


def find_children(parent_id, all_data):
    children = [data for data in all_data if data['pid'] == parent_id]
    for child in children:
        child['children'] = find_children(child['id'], all_data)
    return children
# 示例用法
# private_key, public_key = generate_key_pair()
# data = {'exp': 'aa', 'SN': 'aaaaeee', "com": '中文'}
# data = json.dumps(data)
# encrypted_data = encrypt(data, public_key)
# print('aaa')
# decrypted_data = decrypt(encrypted_data, private_key)
# license = generate_license(data, private_key)

# print("Original Data:", json.loads(data))
# print("Encrypted Data:", encrypted_data)
# print("Decrypted Data:", decrypted_data)
# print("License:", license)
