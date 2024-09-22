#!/bin/bash

##
source ./var.sh
function os_init() {
  yum install bridge-utils -y
  echo 'net.bridge.bridge-nf-call-iptables = 1' >>/etc/sysctl.conf
  echo 'net.bridge.bridge-nf-call-ip6tables = 1' >>/etc/sysctl.conf
  echo br_netfilter >/etc/modules-load.d/br_netfilter.conf
  sysctl -p
  systemctl stop firewalld
  systemctl disable firewalld
  sed -i 's/SELINUX=enforcing$/SELINUX=disabled/g' /etc/selinux/config
  setenforce 0
  systemctl disable NetworkManager.service
  timedatectl set-timezone Asia/Shanghai
}

function ntpd() {
  yum install -y chrony
  systemctl enable chronyd
  systemctl start chronyd
}

function host_init() {
  10.10.162.38 master.openstack
  10.10.162.39 node1.openstack
}
