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
        "ALTER TABLE openstack_host ADD COLUMN ram_allocation_ratio INT;",
        "ALTER TABLE openstack_host ADD COLUMN cpu_allocation_ratio INT;",
        "ALTER TABLE openstack_volume ADD COLUMN is_bootable tinyint(1);",
        "ALTER TABLE sys_logs MODIFY instance VARCHAR(255);",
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
