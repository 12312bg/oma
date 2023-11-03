# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  update_sql.py
@time   :  2023/8/15  11:33
@version:  1.0
@Desc   :  None
"""
import pymysql

connection = pymysql.connect(host='127.0.0.1', user='root', password='Root123!', database='oma', port=3307)
cursor = None
try:
    cursor = connection.cursor()
    sql_statements = [
        "ALTER TABLE safe_network_nat ADD name VARCHAR(255);",
        "ALTER TABLE safe_network_nat ADD oidc_client_id VARCHAR(255);",
        "ALTER TABLE safe_network_nat ADD oidc_client_secret VARCHAR(255);",
        "ALTER TABLE safe_network_nat ADD token VARCHAR(255);",
        "ALTER TABLE openstack_host ADD ipmi_ip VARCHAR(255);",
    ]
    for statement in sql_statements:
        try:
            cursor.execute(statement)
            result = cursor.fetchall()
            print(result)
        except pymysql.Error as e:
            print("Error executing {} - {}".format(statement, str(e)))
    # 提交事务
    connection.commit()

finally:
    # 关闭游标和连接
    if cursor:
        cursor.close()
    connection.close()
