#!/usr/bin/env bash
source /admin-openrc.sh
openstack quota set \
--ram -1 \
--cores -1 \
--instances -1 \
--volumes -1 \
--gigabytes -1 \
--floating-ips -1 \
--networks -1 \
--routers -1 \
--subnets -1 \
--ports -1  \
--snapshots -1 \
admin
openstack service list