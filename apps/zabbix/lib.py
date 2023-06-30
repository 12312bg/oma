# coding: utf-8
import requests
import json
import uuid
import time
import sys
try:
    from rich import print
except Exception:
    pass


class ZabbixApi(object):
    def __init__(self, zabbix_url, username=None, password=None, port=None):
        self.zabbix_url = zabbix_url
        self.headers = {"Content-Type": "application/json-rpc"}
        self.data = {
            "jsonrpc": "2.0",
            "id": str(uuid.uuid1()),
            "auth": None,
        }
        self.username = username
        self.password = password
        self.get_user_token(username=self.username, password=self.password)

    def result_data(self, status, data):
        result = {}
        if status:
            result['code'] = 200
            result['msg'] = "执行成功"
            result['data'] = data
        else:
            result['code'] = 500
            result['msg'] = "执行失败"
            result['data'] = data
        return result

    def post_action(self, data):
        """post请求"""
        result = {}
        req = requests.post(self.zabbix_url, data=json.dumps(
            data), headers=self.headers, timeout=60)
        if req.status_code == 200:
            dict_data = json.loads(req.text)
            if dict_data.get('error'):
                result['code'] = 500
                result['msg'] = "post 请求失败"
                result['data'] = dict_data.get('error')
                return result
            else:
                result['code'] = req.status_code
                result['msg'] = "post 请求成功"
                result['data'] = dict_data['result']
                return result
        else:
            result['code'] = req.status_code
            result['msg'] = "post 请求失败"
            result['data'] = None
            return result

    def get_action(self, data):
        """get请求"""
        result = {}
        req = requests.get(self.zabbix_url, data=json.dumps(
            data), headers=self.headers, timeout=60)
        if req.status_code == 200:
            dict_data = json.loads(req.text)
            if dict_data.get('error'):
                result['code'] = 500
                result['msg'] = "post 请求失败"
                result['data'] = dict_data.get('error')
                return result
            else:
                result['code'] = req.status_code
                result['msg'] = "post 请求成功"
                result['data'] = dict_data['result']
                return result
        else:
            result['code'] = req.status_code
            result['msg'] = "post 请求失败"
            result['data'] = None
            return result

    def get_user_token(self, username, password):
        """获取token"""
        self.data['method'] = "user.login"
        self.data['params'] = {
            "user": username,
            "password": password
        }
        data = self.post_action(self.data)
        if data.get('code') == 200:
            data['token'] = data.get('data')
            data['msg'] = data.get('msg') + ' == 认证成功'
            data.pop('data')
            self.token = data
        else:
            data['msg'] = "获取token失败"
            self.token = data
        return self.token

    def zabbix_action(self, method, params, auth=None):
        """zabbix请求"""
        self.data['method'] = method
        self.data['params'] = params
        self.data['auth'] = self.token.get('token')
        self.data['id'] = str(uuid.uuid1())
        return self.post_action(self.data)

    def zabbix_get(self, method, params, auth=None):
        """zabbix请求"""
        self.data['method'] = method
        self.data['params'] = params
        self.data['auth'] = self.token.get('token')
        self.data['id'] = str(uuid.uuid1())
        return self.get_action(self.data)

    def get_template_id(self, template_name):
        """获取模板id"""
        method = "template.get"
        params = {
            "output": "templateid",
            "filter": {
                "name": [
                    template_name,
                ]
            }
        }
        template_id = self.zabbix_action(method, params, self.token)
        return template_id

    def get_host_group_id(self, group_name):
        """获取组id"""
        method = "hostgroup.get"
        params = {
            "output": "groupid",
            "filter": {
                "name": [
                    group_name
                ]
            }
        }
        group_id = self.zabbix_action(method, params, self.token)
        return group_id

    def check_host_ip(self, ip):
        """检查监控ip是否存在"""
        method = "host.get"
        params = {
            "output": "extend",
            "filter": {
                "ip": ip
            }
        }
        ret = self.zabbix_action(method, params, self.token.get('token'))
        return ret

    def check_host_name(self, hostname):
        """检查hostname是否存在"""
        method = "host.get"
        params = {
            "output": ["host", 'hostid', 'status', 'available'],
            "filter": {
                "host": hostname
            }
        }
        ret = self.zabbix_action(method, params, self.token)
        return ret

    def hostname_list(self, hostname='', hostid='', status='', available='', limit=50):
        """"""
        method = "host.get"
        params = {
            "output": ["host", 'hostid', 'status', 'available'],
            "filter": {
                "host": hostname,
                "hostid": hostid,
                "status": status,
                "available": available
            },
            "limit": limit,
            "limitSelects": limit
        }
        ret = self.zabbix_action(method, params, self.token)
        return ret

    def get_all_ip(self):
        """
        获取所有IP地址
        :return:
        """
        method = "hostinterface.get"
        params = {
            "output": 'extend',
        }
        try:
            if self.token.get('code') == 200:
                ret = self.zabbix_action(
                    method, params, self.token.get('token'))
                ret = self.result_data(status=True, data=ret)
                return ret
            else:
                ret = ''
        except Exception:
            ret = self.result_data(status=False, data=None)
        return ret

    def host_add(self, data):
        """添加主机"""
        method = "host.create"
        for i in data:
            hostname = i['hostname']
            ip = i['ip']
            template_id = self.get_template_id(i['template_name'])
            group_id = self.get_host_group_id(i['host_group'])
            check_ip = self.check_host_ip(ip)
            check_hostname = self.check_host_name(hostname)
            params = {
                "host": hostname,
                "interfaces": [
                    {
                        "type": 1,
                        "main": 1,
                        "useip": 1,
                        "ip": ip,
                        "dns": "",
                        "port": "10050"
                    }
                ],
                "groups": group_id,
                "templates": template_id
            }
            if template_id and group_id and not check_ip and not check_hostname:
                self.zabbix_action(method, params, self.token)
            else:
                if check_hostname:
                    print('该主机名称已存在')
                if check_ip:
                    print('该监控ip已存在')
                if not template_id:
                    print('该模板不存在')
                if not group_id:
                    print('该主机组不存在')

    def get_interface(self, ip=""):
        """
        主机接口list
        :return:
        """
        method = "hostinterface.get"
        params = {
            "output": "extend",
            "filter": {
                "ip": ip
            },
        }
        try:
            if self.token.get('code') == 200:
                ret = self.zabbix_action(
                    method, params, self.token.get('token'))
                return ret
            else:
                ret = {'code': 501, 'msg': '失败', 'data': []}
        except Exception:
            ret = self.result_data(status=False, data=None)
        return ret

    def inerface_update(self):
        """
        主机接口修改
        :return:
        """
        method = "hostinterface.update"

        intercace_data = self.interface_list()
        for i in intercace_data.get('data'):
            params = {
                "interfaceid": i.get("interfaceid"),
                "port": "10053"
            }
            ret = self.zabbix_action(method, params, self.token.get('token'))
            return ret

    def get_items(self, key=[], hostid="", limit=10):
        """获取监控项"""
        method = "item.get"
        params = {
            "output": ["itemids", "key_", "name", "hostid", "trends", "history", "delay", "status", "value_type", "error"],
            "filter": {
                "hostid": hostid,
                "key_": key
            },
            "limit": limit,
        }
        items_data = self.zabbix_action(method, params, self.token)
        return items_data

    def get_history_data(self, itemids=[], limit=100, time_from=int(time.time()) - 600, time_till=int(time.time()), history=3):
        """获取历史数据 默认10分钟历史"""
        method = "history.get"
        params = {
            "output": "extend",
            "history": history,
            "sortfield": "clock",
            "sortorder": "DESC",
            "limit": limit,
            "itemids": itemids,
            "time_from": time_from,
            "time_till": time_till,
        }
        history_data = self.zabbix_action(method, params, self.token)
        return history_data


class ZabbixData:
    """{
        'itemid': '112422',
        'clock': '1678268262',
        'value': '64493162496',
        'ns': '206440578'
    },"""

    def __init__(self, zabbix_url, username, password, prot=80):
        self.zabbix_url = zabbix_url
        self.zabbix_user = username
        self.zabbix_pwd = password
        self.zabbix_api = ZabbixApi(
            zabbix_url=zabbix_url, username=username, password=password)

    def get_hostname_list(self):
        hostname_data = self.zabbix_api.hostname_list(limit=30)
        return hostname_data

    @staticmethod
    def time_format(self, *args, **kwargs):
        start_time = kwargs.get('start_time', int(time.time()) - 60 * 60 * 2)
        end_time = kwargs.get("end_time", int(time.time()))
        if len(str(start_time)) == 13:
            start_time = int(int(start_time) / 1000)
            end_time = int(int(end_time) / 1000)
        elif len(str(start_time)) == 10:
            start_time = int(start_time)
            end_time = int(end_time)
        else:
            start_time_date = ' '.join(start_time.split(' ')[0:5])
            end_time_date = ' '.join(end_time.split(' ')[0:5])
            start_time = int(time.mktime(time.strptime(
                start_time_date, "%a %b %d %Y %H:%M:%S")))
            end_time = int(time.mktime(time.strptime(
                end_time_date, "%a %b %d %Y %H:%M:%S")))
        return start_time, end_time

    def host_info(self, ip, item_key=[]):
        info_data = {
            "hostid": "",
            "itemids": [],
            "name": [],
            "key": [],
            "item_info": {},
            "key_data": {}
        }
        hostid = self.zabbix_api.get_interface(ip=ip)
        if hostid.get('code') == 200 and hostid.get('data'):
            hostid = hostid['data'][0]['hostid']
            info_data['hostid'] = hostid
            itemids_data = self.zabbix_api.get_items(
                key=item_key, hostid=hostid, )
            if itemids_data.get('code') == 200:
                for i in itemids_data['data']:
                    info_data['itemids'].append(i['itemid'])
                    info_data['key'].append(i['key_'])
                    info_data['name'].append(i['name'])
                    info_data['item_info'][i['itemid']] = {"name": i['name'], "key": i["key_"], "itemid": i['itemid'], "value_type": i["value_type"], "trends": i["trends"],
                                                           "history": i["history"], "delay": i["delay"], "error": i["error"]}
                    info_data['key_data'][i['key_']] = {"name": i['name'], "key": i["key_"], "itemid": i['itemid'], "value_type": i["value_type"], "trends": i["trends"],
                                                        "history": i["history"], "delay": i["delay"], "error": i["error"]}
        else:
            info_data = {}

        return info_data

    def host_list(self, ip=[], item_key=[], limit=10):
        """
        主机信息:主机id 主机监控项信息
        """
        info_data = {
            "hostids": [],
            "itemids": [],
            "name": [],
            "key": [],
            "item_info": {},
            "key_data": {},
            "host_ip": {}
        }
        hostid = self.zabbix_api.get_interface(ip=ip)
        if hostid.get('code') == 200 and hostid.get('data'):
            for h in hostid['data']:
                hostid = h['hostid']
                info_data['hostids'].append(hostid)
                info_data["host_ip"][hostid] = h['ip']
                info_data['hostid'] = hostid
                itemids_data = self.zabbix_api.get_items(
                    key=item_key, hostid=hostid, limit=limit)
                if itemids_data.get('code') == 200:
                    itemid_data = {}
                    key_data = {}
                    for i in itemids_data['data']:
                        info_data['itemids'].append(i['itemid'])
                        info_data['key'].append(i['key_'])
                        info_data['name'].append(i['name'])
                        item_data = {"name": i['name'], "key": i["key_"], "itemid": i['itemid'], "value_type": i["value_type"], "trends": i["trends"],
                                     "history": i["history"], "delay": i["delay"], "error": i["error"]}
                        itemid_data[i['itemid']] = item_data
                        key_data[i['key_']] = item_data
                    info_data['item_info'][hostid] = itemid_data
                    info_data['key_data'][hostid] = key_data

        else:
            info_data = {}

        return info_data

    def get_mem(self, ip, start_time=None, end_time=None):
        data = {}
        mem_data = {
            'xdata': [],
            "ydata": [],
            "ydata2": []
        }
        start_time, end_time = self.time_format(self, start_time, end_time)
        host_info = self.host_info(
            ip, item_key=["vm.memory.size[available]", "vm.memory.size[total]"])
        if host_info:
            zabbix_data = self.zabbix_api.get_history_data(itemids=host_info['itemids'][0], history=int(host_info["item_info"][host_info['itemids'][0]].get("value_type")),
                                                           limit=5000,
                                                           time_from=start_time, time_till=end_time)
            mem_tatol = self.zabbix_api.get_history_data(itemids=host_info['itemids'][1], history=int(host_info["item_info"][host_info['itemids'][1]].get("value_type")),
                                                         limit=5000,
                                                         time_from=start_time, time_till=end_time)
            data['meta'] = host_info
            if zabbix_data.get('code') == 200 and zabbix_data.get('data'):
                for m in zabbix_data.get('data'):
                    if zabbix_data['data'].index(m) == 0:
                        mem_data['xdata'].append(time.strftime(
                            "%m-%d %H", time.localtime(start_time)))
                        mem_data['ydata'].append(
                            int(int(m.get('value')) / 1024 / 1024 / 1024))
                    elif zabbix_data['data'].index(m) == len(zabbix_data) - 1:
                        mem_data['xdata'].append(time.strftime(
                            "%m-%d %H", time.localtime(end_time)))
                        mem_data['ydata'].append(
                            int(int(m.get('value')) / 1024 / 1024 / 1024))
                    else:
                        mem_data['xdata'].append(time.strftime(
                            "%m-%d %H", time.localtime(int(m.get('clock')))))
                        mem_data['ydata'].append(
                            int(int(m.get('value')) / 1024 / 1024 / 1024))
                data['data'] = mem_data
            if mem_tatol.get('code') == 200:
                for i in mem_tatol.get('data'):
                    mem_data['ydata2'].append(
                        int(int(i.get('value')) / 1024 / 1024 / 1024))
                data['data'] = mem_data
        return data

    def get_data(self, ip, key: list, start_time=None, end_time=None):
        data = {}
        start_time, end_time = self.time_format(self, start_time, end_time)
        host_info = self.host_info(ip, item_key=key)
        if host_info:
            data['meta'] = host_info
            if host_info.get('itemids'):
                for k in key:
                    itemid = host_info['key_data'][k].get("itemid")
                    history = host_info['key_data'][k].get("value_type")
                    name = host_info['key_data'][k].get("name")
                    z_data = self.zabbix_api.get_history_data(
                        itemids=itemid, history=history, limit=5000, time_from=start_time, time_till=end_time)
                    if z_data.get('code') == 200:
                        ydata = []
                        xdata = []
                        for d in z_data.get('data'):
                            if z_data['data'].index(d) == 0:
                                xdata.append(time.strftime(
                                    "%m-%d %H", time.localtime(start_time)))
                                ydata.append(d.get('value'))
                            elif z_data['data'].index(d) == len(z_data['data']) - 1:
                                xdata.append(time.strftime(
                                    "%m-%d %H", time.localtime(end_time)))
                                ydata.append(d.get('value'))
                            else:
                                xdata.append(time.strftime(
                                    "%m-%d %H", time.localtime(int(d.get('clock')))))
                                ydata.append(d.get('value'))
                        data[k] = {"ydata": ydata,
                                   "xdata": xdata, "name": name}
        return data

    def get_data_list(self, ip: list, key: list = [], start_time=None, end_time=None, limit=5000):
        data = {}
        start_time, end_time = self.time_format(self, start_time, end_time)
        host_info = self.host_list(ip, item_key=key)
        if host_info:
            data['meta'] = host_info
            if host_info.get('itemids'):
                for hostid, items in host_info['item_info'].items():
                    host_data = {}
                    for itemid, value in items.items():
                        itemid = itemid
                        history = value.get("value_type")
                        name = value.get("name")
                        key = value.get("key")
                        z_data = self.zabbix_api.get_history_data(
                            itemids=itemid, history=history, limit=limit, time_from=start_time, time_till=end_time)
                        if z_data.get('code') == 200:
                            ydata = []
                            xdata = []
                            for d in z_data.get('data'):
                                if z_data['data'].index(d) == 0:
                                    xdata.append(time.strftime(
                                        "%m-%d %H", time.localtime(start_time)))
                                    ydata.append(d.get('value'))
                                elif z_data['data'].index(d) == len(z_data['data']) - 1:
                                    xdata.append(time.strftime(
                                        "%m-%d %H", time.localtime(end_time)))
                                    ydata.append(d.get('value'))
                                else:
                                    xdata.append(time.strftime(
                                        "%m-%d %H", time.localtime(int(d.get('clock')))))
                                    ydata.append(d.get('value'))
                            host_data[key] = {"ydata": ydata,
                                              "xdata": xdata, "name": name}
                    data[host_info["host_ip"][hostid]] = host_data
        return data
