# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  update_sql.py
@time   :  2023/8/15  11:33
@version:  1.0
@Desc   :  None
"""
import pymysql
import json


class MyMysql:
    def __init__(self, host, user, password, database, port):
        self.connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            cursorclass=pymysql.cursors.DictCursor)
        self.cursor = self.connection.cursor()

    def execute_query(self, query):
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        return result

    def execute_ALTER(self, query):
        self.cursor.execute(query)
        self.connection.commit()

    def execute_update(self, query):
        self.cursor.execute(query)
        self.connection.commit()

    def execute_batch(self, sqls):
        try:
            for sql in sqls:
                self.cursor.execute(sql)
            self.connection.commit()
        except Exception as e:
            print('----------')
            # self.connection.rollback()
            print(e)

    def close(self):
        self.cursor.close()
        self.connection.close()


connection = MyMysql(host='127.0.0.1', user='root', password='Root123!', database='oma', port=3307)
try:
    sql_statements = [
        "UPDATE rbac_users SET is_superman = 1 WHERE user_name='admin';",
        "ALTER TABLE openstack_host ADD ssh_port INT(11) DEFAULT 22;",
        "ALTER TABLE openstack_host ADD hostname VARCHAR(255);",
        "ALTER TABLE openstack_image ADD is_protected tinyint(11);"
    ]
    connection.execute_batch(sql_statements)
    connection.close()
except:
    connection.close()
