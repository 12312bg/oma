#!/usr/bin/env bash

work_dir = '/opt/software/data/'
mkdir -p /opt/software/data/prometheus/
docker run -d --net=host --name prometheus \
--restart=always \
-v /opt/software/data/prometheus/:/data  \
-v /opt/software/data/prometheus/prometheus.yml:/data/prometheus.yml \
prom/prometheus \
--config.file=/data/prometheus.yml \
--web.enable-lifecycle \
--storage.tsdb.retention=30d

docker run -ti -d --net=host --name node_exporter  --restart=always prom/node-exporter