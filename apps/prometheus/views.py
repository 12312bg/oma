#
import json
from fastapi import APIRouter, Depends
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

prometheus_router = APIRouter(tags=['prometheus'])


@prometheus_router.post("/prometheus/version", summary="prometheus version")
async def prometheus_version(db=Depends(get_db)):
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0:1]}:9090"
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
        if not prometheus.check:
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
            df['time'] = df['time'].dt.strftime('%Y-%m-%d %H:%M:%S')
            grouped_data = df.groupby(df['time']).apply(lambda x: x.drop(columns=['time']).to_dict(orient='records')).to_dict()
            for date in grouped_data:
                tmp = {'日期': date}
                for i in grouped_data[date]:
                    if i['device'] not in ['sda','sdb','sdc','nvme0n1','nvme0n1p4','nvme0n1p3']:
                        continue
                    if i['device'] not in columns:
                        columns.append(i['device'])
                    tmp[i['device']] = i['value']
                rows.append(tmp)
    data = {'rows': rows, "columns": columns, }
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/mem", summary="prometheus mem")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns':['日期','total','used']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.check:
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
                rows.append({'日期': dt.strftime('%Y-%m-%d %H:%M:%S'),'total':int(total[0]['values'][1][1]), "used": int(v[1]) })
    data['rows'] = rows
    return respon_2000(data=data)


@prometheus_router.post("/prometheus/cpu", summary="prometheus mem")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    data = {'columns':['日期','cpu']}
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0]}:{cluster.url.split(':')[1]}:9090"
        prometheus = PrometheusApi(url=url)
        if not prometheus.check:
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
