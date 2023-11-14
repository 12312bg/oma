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

    def execute_update(self, query):
        self.cursor.execute(query)
        self.connection.commit()

    def select_all(self, table):
        query = f"SELECT * FROM {table};"
        result = self.execute_query(query)
        return result

    def select_by_id(self, table, id):
        query = f"SELECT * FROM {table} WHERE id = {id};"
        result = self.execute_query(query)
        return result

    def insert(self, table, values):
        columns = ', '.join(values.keys())
        data = ', '.join([f"'{value}'" for value in values.values()])
        query = f"INSERT INTO {table} ({columns}) VALUES ({data});"
        self.execute_update(query)

    def update(self, table, id, values):
        data = ', '.join([f"{column}='{value}'" for column, value in values.items()])
        query = f"UPDATE {table} SET {data} WHERE id = {id};"
        self.execute_update(query)

    def delete(self, table, id):
        query = f"DELETE FROM {table} WHERE id = {id};"
        self.execute_update(query)

    def alter_filed(self, table, filed, ty):
        query = f"ALTER TABLE {table} MODIFY {filed} {ty};"
        self.execute_query(query)

    def add_filed(self, table, filed, ty):
        query = f"ALTER TABLE {table} ADD {filed} {ty};"
        self.execute_query(query)

    def commit(self):
        self.connection.commit()

    def update_admin(self):
        self.update(table='rbac_users', id=1, values={'is_superman': 1})

    def close(self):
        self.connection.close()


def export_sql():
    connection = MyMysql(host='172.16.12.20', user='bfdadmin', password='bfd123', database='oma', port=3306)
    data_dict = {}
    for i in connection.execute_query('show tables'):
        table = i['Tables_in_oma']
        desc = connection.execute_query(f'desc  {table}')
        tmp = {}
        for f in desc:
            tmp[f['Field']] = f
        data_dict[table] = tmp
    f = open('./sql.json', 'w')
    f.write(json.dumps(data_dict))
    f.close()
    connection.close()


def create_alter_query(field_data, table_name, type='add'):
    field_name = field_data['Field']
    field_type = field_data['Type']
    field_null = field_data['Null']
    field_key = field_data['Key']
    field_default = field_data['Default']
    field_extra = field_data['Extra']
    if type == "add":
        alter_query = f"ALTER TABLE {table_name} ADD {field_name} {field_type}"
    else:
        alter_query = f"ALTER TABLE {table_name} MODIFY {field_name} {field_type}"
    if field_null == 'YES':
        alter_query += " NULL"
    else:
        alter_query += " NOT NULL"
    if field_key == 'PRI':
        alter_query += " PRIMARY KEY"
    if field_default is not None:
        alter_query += f" DEFAULT '{field_default}'"
    alter_query += f" {field_extra}"
    return alter_query


def import_sql():
    f = open('./sql.json', 'r')
    file = f.read()
    f.close()
    sql_dict = json.loads(file)
    # print(sql_dict)
    connection = MyMysql(host='127.0.0.1', user='root', password='Root123!', database='oma', port=3307)
    connection.update_admin()
    local_sql = {}
    for i in connection.execute_query('show tables'):
        table_name = i['Tables_in_oma']
        desc = connection.execute_query(f'desc  {table_name}')
        tmp = {}
        for f in desc:
            tmp[f['Field']] = f
        local_sql[table_name] = tmp
    for table in sql_dict:
        if local_sql.get(table) is None:
            connection.execute_query(f"create table {table}")
            for filed in sql_dict[table]:
                query = create_alter_query(sql_dict[table][filed], table)
                connection.execute_query(query)
        else:
            for filed_name in sql_dict[table]:
                if local_sql[table].get(filed_name) is None:
                    query = create_alter_query(sql_dict[table][filed_name], table, type='add')
                    connection.execute_query(query)
                    connection.commit()
                else:
                    if sql_dict[table][filed_name] != local_sql[table].get(filed_name):
                        query = create_alter_query(sql_dict[table][filed_name], table, type='update')
                        connection.execute_query(query)
                        connection.commit()
    connection.close()


import_sql()
# try:
#     sql_statements = [
#         "ALTER TABLE safe_network_nat ADD name VARCHAR(255);",
#         "ALTER TABLE safe_network_nat ADD oidc_client_id VARCHAR(255);",
#         "ALTER TABLE safe_network_nat ADD oidc_client_secret VARCHAR(255);",
#         "ALTER TABLE safe_network_nat ADD token VARCHAR(255);",
#         "ALTER TABLE openstack_host ADD ipmi_ip VARCHAR(255);",
#     ]
#     for query in sql_statements:
#         try:
#             connection.execute_query(query=query)
#         except pymysql.Error as e:
#             print("Error executing")
#     connection.close()
# except:
#     pass
