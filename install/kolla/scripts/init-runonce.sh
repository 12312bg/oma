#!/usr/bin/env bash
yum install openstack-utils -y
source /opt/software/oma/install/kolla/admin-openrc.sh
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
net_group=`openstack security group list|awk '{print $2}'| grep -vE '^ID|^ |^$'`
openstack security group rule create --protocol icmp --dst-port -1 --remote-ip 0.0.0.0/0  $net_group >/dev/null 2>&1
openstack security group rule create --ingress --protocol icmp --dst-port -1 --remote-ip 0.0.0.0/0 default >/dev/null 2>&1
openstack security group rule create --egress --protocol icmp --dst-port -1 --remote-ip 0.0.0.0/0 default >/dev/null 2>&1
openstack security group rule create --ingress --protocol tcp --remote-ip 0.0.0.0/0 default >/dev/null 2>&1
openstack security group rule create --egress --protocol tcp --remote-ip 0.0.0.0/0 default >/dev/null 2>&1
openstack security group rule create --ingress --protocol udp --remote-ip 0.0.0.0/0 default >/dev/null 2>&1
openstack security group rule create --egress --protocol udp --remote-ip 0.0.0.0/0 default >/dev/null 2>&1

poid=$(openstack project list | grep admin | cut -b 3-34)
usid=$(openstack user list | grep cinder | cut -b 3-34)
echo $poid $usid
openstack-config --set /etc/kolla/cinder-volume/cinder.conf DEFAULT cinder_internal_tenant_project_id $poid
openstack-config --set /etc/kolla/cinder-volume/cinder.conf DEFAULT cinder_internal_tenant_user_id $usid
openstack-config --set /etc/kolla/cinder-api/cinder.conf DEFAULT cinder_internal_tenant_project_id $poid
openstack-config --set /etc/kolla/cinder-api/cinder.conf DEFAULT cinder_internal_tenant_user_id $usid
openstack-config --set /etc/kolla/cinder-backup/cinder.conf DEFAULT cinder_internal_tenant_project_id $poid
openstack-config --set /etc/kolla/cinder-backup/cinder.conf DEFAULT cinder_internal_tenant_user_id $usid
openstack-config --set /etc/kolla/cinder-scheduler/cinder.conf DEFAULT cinder_internal_tenant_project_id $poid
openstack-config --set /etc/kolla/cinder-scheduler/cinder.conf DEFAULT cinder_internal_tenant_user_id $usid
openstack-config --set  /etc/kolla/nova-libvirt/libvirtd.conf '' listen_addr '"0.0.0.0"'
openstack service list