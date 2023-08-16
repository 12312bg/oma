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

cursor = conn.cursor()
sql0 = "ALTER TABLE openstack_host ADD COLUMN ram_allocation_ratio INT"
sql1 = "ALTER TABLE openstack_host ADD COLUMN cpu_allocation_ratio INT"
sql2 = "ALTER TABLE openstack_volume ADD COLUMN is_bootable tinyint(1)"
cursor.execute(sql0)
cursor.execute(sql1)
cursor.execute(sql2)
conn.commit()

cursor.close()
conn.close()
