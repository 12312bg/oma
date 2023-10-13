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
import secrets, base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding


def random_str(num: int):
    """随机数据生成"""
    hh = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    salt = ''
    for i in range(num):
        salt += random.choice(hh)
    return salt


def generate_random_string(length):
    # 生成随机字节流
    random_bytes = secrets.token_bytes(length)
    random_string = base64.b64encode(random_bytes).decode("utf-8")
    return random_string[:length]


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
def creatersa():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )
    # PEM格式化
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    public_key = private_key.public_key()
    # PEM格式化
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    # 将私钥保存到文件
    with open("private_key.pem", "wb") as private_file:
        private_file.write(private_pem)

    # 将公钥保存到文件
    with open("public_key.pem", "wb") as public_file:
        public_file.write(public_pem)


# 加密函数
def encrypt(message, public_key):
    ciphertext = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext


# 解密函数
def decrypt(ciphertext, private_key):
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext.decode()


def read_pem_public_key(pem_file_path):
    with open(pem_file_path, "rb") as pem_file:
        pem_data = pem_file.read()
        # 解析 PEM 格式的公钥
        public_key = serialization.load_pem_public_key(pem_data, backend=default_backend())
    return public_key


def read_pem_private_key(pem_file_path, password=None):
    with open(pem_file_path, "rb") as pem_file:
        pem_data = pem_file.read()
        private_key = serialization.load_pem_private_key(pem_data, password)
    return


# 生成License
def generate_license(data, public_key):
    encrypted_data = encrypt(data, public_key)
    license = encrypted_data.hex()
    return license


# 解密License
def decrypt_license(plaintext, private_key):
    ciphertext = bytes.fromhex(plaintext)
    data = decrypt(ciphertext, private_key)
    return data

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
