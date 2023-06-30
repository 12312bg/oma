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
import multiprocessing
import threading
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes
import json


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
