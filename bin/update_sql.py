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
        self.connection = pymysql.connect(host=host, user=user, password=password, database=database, port=port,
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

    def select_all(self, table):
        query = f"SELECT * FROM {table}"
        result = self.execute_query(query)
        return result

    def select_by_id(self, table, id):
        query = f"SELECT * FROM {table} WHERE id = {id}"
        result = self.execute_query(query)
        return result

    def insert(self, table, values):
        columns = ', '.join(values.keys())
        data = ', '.join([f"'{value}'" for value in values.values()])
        query = f"INSERT INTO {table} ({columns}) VALUES ({data})"
        self.execute_update(query)

    def update(self, table, id, values):
        data = ', '.join([f"{column}='{value}'" for column, value in values.items()])
        query = f"UPDATE {table} SET {data} WHERE id = {id}"
        self.execute_update(query)

    def delete(self, table, id):
        query = f"DELETE FROM {table} WHERE id = {id}"
        self.execute_update(query)

    def alter_filed(self, table, filed, ty):
        query = f"ALTER TABLE {table} MODIFY {filed} {ty}"
        self.execute_query(query)

    def close(self):
        self.connection.close()


connection = MyMysql(host='127.0.0.1', user='root', password='Root123!', database='oma', port=3307)
try:
    sql_statements = [
        "UPDATE rbac_users SET is_superman = 1 WHERE user_name='admin';"
    ]
    for query in sql_statements:
        try:
            connection.execute_update(query=query)
        except pymysql.Error as e:
            print("Error executing")
    connection.execute_ALTER(query="ALTER TABLE openstack_host ADD ssh_port INT(11) DEFAULT 22;")
    connection.execute_ALTER(query="ALTER TABLE openstack_image ADD is_protected tinyint(11);")
    connection.close()
except:
    connection.close()
