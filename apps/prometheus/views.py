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
        ips = prometheus.get_up_nodes()
        print(ips)
        if request_data.ip in ips:
            start_time = parse_datetime("1d")
            end_time = parse_datetime("now")
            if request_data.type == "read":
                query = f"rate(node_disk_read_bytes_total{{ip='{request_data.ip}'}}[5m])"
            else:
                query = f"rate(node_disk_written_bytes_total{{ip='{request_data.ip}'}}[5m])"
            ret = prometheus.get_query_range(query, start_time, end_time, step='30')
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
    data = []
    rows = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0:1]}:9090"
        prometheus = PrometheusApi(url=url)
        ips = prometheus.get_up_nodes()
        start_time = parse_datetime("1d")
        end_time = parse_datetime("now")
        if request_data.ip in ips:
            query_total = f"node_memory_MemTotal_bytes{{ip={request_data.ip}}}"
            query_used = f"node_memory_MemTotal_bytes{{ip={request_data.ip}}} - node_memory_MemAvailable_bytes{{ip={request_data.ip}}}"

            total = prometheus.get_query(query_total)
            used = prometheus.get_query_range(query_used, start_time, end_time, step='30')
            for v in used[0]['values']:
                rows.append({'日期': v[0], "used": v[1], })
    return data


@prometheus_router.post("/prometheus/cpu", summary="prometheus mem")
async def prometheus_reload(request_data: DataInfo, db=Depends(get_db)):
    data = []
    cluster = cluster_db.get_filter(db=db)
    if cluster:
        url = f"{cluster.url.split(':')[0:1]}:9090"
        prometheus = PrometheusApi(url=url)
        ret = prometheus.reload_config()
    return data
