#
import json
from itertools import groupby
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from utils.response import respon_200, respon_2000
from .libs import PrometheusApi
from .schemas import PageList, DataInfo
from db.database import get_db
from prometheus_api_client.utils import parse_datetime
from prometheus_api_client import MetricRangeDataFrame
from datetime import timedelta
from core.config import settings
from apps.common.depends import check_permission, get_active_user
from apps.openstack.crud import cluster_db
import datetime
import pytz

prometheus_router = APIRouter(tags=['prometheus'])


@prometheus_router.post("/prometheus/version", summary="prometheus version")
async def prometheus_version(db=Depends(get_db)):
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        ret = prometheus.get_version()
        data = json.loads(ret)
    else:
        data = {}
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/reload", summary="prometheus reload")
async def prometheus_reload(db=Depends(get_db)):
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0:1]}:9090"
        prometheus = PrometheusApi(url=url)
        ret = prometheus.reload_config()
        if ret.status_code == 200:
            return respon_2000(data='')
    else:
        return respon_2000(data='ok')


@prometheus_router.post("/prometheus/disk", summary="prometheus disk")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    rows = []
    columns = ['日期']
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("8h")
        end_time = parse_datetime("now")
        query = ''
        if request_data.ip:
            if request_data.type == "read":
                query = f"rate(node_disk_read_bytes_total{{ip='{request_data.ip}'}}[1m])"
            else:
                query = f"rate(node_disk_written_bytes_total{{ip='{request_data.ip}'}}[1m])"
        if request_data.job:
            if request_data.type == "read":
                query = f"rate(node_disk_read_bytes_total{{job='{request_data.job}'}}[1m])"
            else:
                query = f"rate(node_disk_written_bytes_total{{job='{request_data.job}'}}[1m])"
        ret = prometheus.get_query_range(query, start_time, end_time, step='60')
        if ret:
            df = MetricRangeDataFrame(ret)
            df['time'] = df.index
            df = df[['time', 'device', 'value', ]]
            df = df.reset_index(drop=True)
            print(df['time'])
            df['time'] = df['time'].dt.tz_localize(pytz.utc)
            # df.to_datetime(df['time'])
            # df['time'] = df['time'].dt.tz_localize(pytz.timezone('Asia/Shanghai'))
            print(df['time'])
            df['time'] = df['time'].dt.strftime('%Y-%m-%d %H:%M:%S')

            grouped_data = df.groupby(df['time']).apply(lambda x: x.drop(columns=['time']).to_dict(orient='records')).to_dict()
            for date in grouped_data:
                tmp = {'日期': date}
                for i in grouped_data[date]:
                    if i['device'] not in ['sda', 'sdb', 'sdc', 'nvme0n1', 'nvme0n1p4', 'nvme0n1p3']:
                        continue
                    if i['device'] not in columns:
                        columns.append(i['device'])
                    tmp[i['device']] = i['value']
                rows.append(tmp)
    data = {'rows': rows, "columns": columns, }
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/mem", summary="prometheus mem")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['日期', 'total', 'used']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("8h")
        end_time = parse_datetime("now")
        query_total = ''
        query_used = ''
        if request_data.ip:
            query_total = f"node_memory_MemTotal_bytes{{ip='{request_data.ip}'}}"
            query_used = f"node_memory_MemAvailable_bytes{{ip='{request_data.ip}'}}"
        if request_data.job:
            query_total = f"node_memory_MemTotal_bytes{{job='{request_data.job}'}}"
            query_used = f"node_memory_MemAvailable_bytes{{job='{request_data.job}'}}"
        total = prometheus.get_query_range(query_total, start_time, end_time, step='30')
        used = prometheus.get_query_range(query_used, start_time, end_time, step='30')
        if total:
            for v in used[0]['values']:
                dt = datetime.datetime.fromtimestamp(v[0])
                rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), 'total': int(total[0]['values'][1][1]), "used": int(v[1])})
    data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/cpu", summary="prometheus mem")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['日期', 'cpu']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("8h")
        end_time = parse_datetime("now")
        query = ''
        if request_data.ip:
            query = f"avg(rate(node_cpu_seconds_total{{ip='{request_data.ip}',mode='system'}}[5m])) by (instance) *100"
        if request_data.job:
            query = f"avg(rate(node_cpu_seconds_total{{job='{request_data.job}',mode='system'}}[5m])) by (instance) *100"
        ret = prometheus.get_query_range(query, start_time, end_time, step='30')
        if ret:
            for v in ret[0]['values']:
                dt = datetime.datetime.fromtimestamp(v[0])
                rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), 'cpu': float(v[1])})
        data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/kvm/mem", summary="prometheus version")
async def prometheus_kvm_mem(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['日期', 'total', 'used']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("2h")
        end_time = parse_datetime("now")
        query_total = f"kvm_mem_total{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}"
        query_used = f"kvm_mem_used{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}"
        total = prometheus.get_query_range(query_total, start_time, end_time, step='15')
        used = prometheus.get_query_range(query_used, start_time, end_time, step='15')
        new = prometheus.get_query(query_total)
        if total and new:
            for v in used[0]['values']:
                dt = datetime.datetime.fromtimestamp(v[0])
                rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), 'total': float(total[0]['values'][1][1]), "used": float(v[1])})
    data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/kvm/cpu", summary="prometheus version")
async def prometheus_kvm_mem(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['日期', 'cpu']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("2h")
        end_time = parse_datetime("now")
        query = f"avg(rate(kvm_cpu_time{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}[1m])) by (instance)"
        ret = prometheus.get_query_range(query, start_time, end_time, step='30')
        new = prometheus.get_query(query)
        if ret and new:
            for v in ret[0]['values']:
                dt = datetime.datetime.fromtimestamp(v[0])
                rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), 'cpu': float(v[1])})
    data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/kvm/disk", summary="prometheus version")
async def prometheus_kvm_mem(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['free', 'used']}
    rows = []

    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        query_used = f"kvm_disk_used{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}"
        query_total = f"kvm_disk_total{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}"
        total = prometheus.get_query(query_total)
        used = prometheus.get_query(query_used)
        for n in range(len(total)):
            total_value = 0
            used_value = 0
            dev = total[n]['metric']['dev']
            if total[n]['value']:
                total_value = float(total[0]['value'][1])
            if used[n]['value']:
                used_value = float(used[n]['value'][1])
            free_value = total_value - used_value
            rows.append({'dev': dev, 'rows': [{'name': 'free', 'value': free_value}, {'name': 'used', 'value': used_value}]})
    data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/kvm/diskio", summary="prometheus version")
async def prometheus_kvm_mem(request_data: DataInfo, db=Depends(get_db)):
    data = {}
    rows = []
    read_data = []
    write_data = []
    columns = ['日期']
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("2h")
        end_time = parse_datetime("now")
        write_query = f"rate(kvm_disk_write_bytes_total{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}[1m])"
        read_query = f"rate(kvm_disk_read_bytes_total{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}[1m])"
        write_ret = prometheus.get_query_range(write_query, start_time, end_time, step='30')
        read_ret = prometheus.get_query_range(read_query, start_time, end_time, step='30')
        dev_read_rows = []
        dev_write_rows = []
        new = prometheus.get_query(read_query)
        if new:
            for n in range(len(write_ret)):
                dev = write_ret[n]['metric']['dev']
                columns.append(dev)
                for read, write in zip(write_ret[n]['values'], read_ret[n]['values']):
                    dt = datetime.datetime.fromtimestamp(read[0])
                    dev_read_rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), "dev": dev, 'value': float(read[1])})
                    dev_write_rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), "dev": dev, "value": float(write[1])})
            # rows.append({'dev': dev, 'rows': dev_rows})

            sorted_data = sorted(dev_read_rows, key=lambda x: x['日期'])
            data_start = sorted_data[0]['日期']
            data_end = sorted_data[-1]['日期']
            groups = groupby(sorted_data, key=lambda x: x['日期'])
            for group, items in groups:
                if group == data_start or group == data_end:
                    _tmp = {'日期': group}
                else:
                    _tmp = {'日期': str(group).split()[-1]}
                for item in items:
                    _tmp[item['dev']] = item['value']
                read_data.append(_tmp)

            write_data_all = sorted(dev_write_rows, key=lambda x: x['日期'])
            groups1 = groupby(write_data_all, key=lambda x: x['日期'])
            for group1, items1 in groups1:
                if group1 == data_start or group1 == data_end:
                    _tmp = {'日期': group1}
                else:
                    _tmp = {'日期': str(group1).split()[-1]}
                for item in items1:
                    _tmp[item['dev']] = item['value']
                write_data.append(_tmp)
    data['read'] = {"rows": read_data, 'columns': columns}
    data['write'] = {"rows": write_data, 'columns': columns}
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/kvm/network", summary="prometheus version")
async def prometheus_kvm_mem(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns': ['日期', '接收', '发送']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"

        prometheus = PrometheusApi(url=url)
        if not prometheus.is_active():
            return respon_2000(data='', msg='prometheus没有启动', code=5003)
        start_time = parse_datetime("4h")
        end_time = parse_datetime("now")
        rx_query = f"rate(kvm_interface_rx_bytes{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}[1m])*8"
        tx_query = f"rate(kvm_interface_tx_bytes{{instance_uuid='{request_data.instance_uuid}',job='kvm_export'}}[1m])*8"
        rx_ret = prometheus.get_query_range(rx_query, start_time, end_time, step='30')
        tx_ret = prometheus.get_query_range(tx_query, start_time, end_time, step='30')
        new = prometheus.get_query(rx_query)
        if new:
            for n in range(len(rx_ret)):
                dev = rx_ret[n]['metric']['dev']
                de_rows = []
                for rx, tx in zip(rx_ret[n]['values'], tx_ret[n]['values']):
                    dt = datetime.datetime.fromtimestamp(rx[0])
                    de_rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'), '接收': float(rx[1]), '发送': float(tx[1])})
                rows.append({'dev': dev, 'rows': de_rows})
    data['rows'] = rows
    return respon_2000(data=data)
