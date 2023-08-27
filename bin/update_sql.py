# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  update_sql.py
@time   :  2023/8/15  11:33
@version:  1.0
@Desc   :  None
"""
import pymysql

conn = pymysql.connect(host='127.0.0.1',
                       user='root',
                       password='Root123!',
                       database='oma', port=3307)
update_sql = [
    "ALTER TABLE openstack_host ADD COLUMN ram_allocation_ratio INT;",
    "ALTER TABLE openstack_host ADD COLUMN cpu_allocation_ratio INT;",
    "ALTER TABLE openstack_volume ADD COLUMN is_bootable tinyint(1);",
    "ALTER TABLE sys_logs MODIFY instance VARCHAR(255);",

]
for sql in update_sql:
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        print(e)
        continue
