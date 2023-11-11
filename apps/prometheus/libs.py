from datetime import datetime, timedelta
from prometheus_api_client import PrometheusConnect, MetricSnapshotDataFrame, MetricRangeDataFrame, Metric, MetricsList
from prometheus_api_client.utils import parse_datetime
from datetime import timedelta
from utils.loggers import logger
import requests


class PrometheusApi:
    def __init__(self, url, disable_ssl=True, headers=None):
        self.url = url
        self.headers = headers
        self.disable_ssl = disable_ssl
        self.prom = PrometheusConnect(url=self.url, headers=self.headers, disable_ssl=self.disable_ssl)

    def is_active(self):
        try:
            self.prom.check_prometheus_connection(params={'timeout': 5})
            return True
        except Exception as e:
            logger.error(e)
            return False

    def get_version(self):
        ret = requests.get(url=f'{self.url}/api/v1/status/buildinfo')
        if ret.status_code == 200:
            return ret.json()
        else:
            return {}

    def reload_config(self):
        ret = requests.post(url=f'{self.url}/-/reload')
        return ret

    def get_metrics(self):
        all_metrics = self.prom.all_metrics()
        return all_metrics

    def get_up_nodes(self):
        data = {'ip': [], 'instance': [], 'job': []}
        query = "node_exporter_build_info"
        label_config = {}
        metric_data = self.prom.get_current_metric_value(query, label_config=label_config)
        for i in metric_data:
            data['ip'].append(i['metric']['ip'])
            data['instance'].append(i['metric']['instance'])
            data['job'].append(i['metric']['job'])
        print(data)
        return data

    def get_label_names(self):
        label_names = self.prom.get_label_names()
        return label_names

    def get_metric_value(self, label_name, params):
        ret = self.prom.get_label_values(label_name, params)
        return ret

    def get_query(self, query: str, params: dict = None):
        """/api/v1/query"""
        ret = self.prom.custom_query(query, params)
        return ret

    def get_range_query(self, metric_name: str,
                        label_config: dict = None,
                        start_time: datetime = (datetime.now() - timedelta(minutes=10)),
                        end_time: datetime = datetime.now(),
                        chunk_size: timedelta = None,
                        store_locally: bool = False,
                        params: dict = None, ):
        """/api/v1/query"""
        ret = self.prom.get_metric_range_data(metric_name, label_config, start_time, end_time, chunk_size, store_locally, params)
        return ret

    def get_query_range(self, query, start_time, end_time, step='30'):
        """/api/v1/query_range"""
        ret = self.prom.custom_query_range(query, start_time, end_time, step=step)
        return ret

    def get_query_aggregation(self, query: str,
                              operations: list,
                              start_time: datetime = None,
                              end_time: datetime = None,
                              step: str = "15",
                              params: dict = None, ):
        """/api/v1/query_range"""
        ret = self.prom.get_metric_aggregation(query, operations, start_time, end_time, step=step, params=params)
        return ret
