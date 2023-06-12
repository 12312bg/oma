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


def random_str(num: int):
    """随机数据生成"""
    hh = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    salt = ''
    for i in range(num):
        salt += random.choice(hh)
    return salt
