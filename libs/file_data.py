# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  file_data.py
@time   :  2023/10/11  10:00
@version:  1.0
@Desc   :  None
"""
import configparser


def ini_frps(file, data, type='update'):
    """data:{'':{}}"""
    config = configparser.ConfigParser()
    config.read(file)
    if type == "update":
        for i in data:
            config[i] = data[i]
        with open(file, 'w') as configfile:
            config.write(configfile)
    return ''
