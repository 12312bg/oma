#!/bin/bash

yum install epel-release -y  
##安装ansible
yum install ansible  -y

## 推荐使用pip安装ansible 主要版本
pip install pbr
pip install 'ansible==2.9.18'
pip install kolla-ansible==9.3.2 --ignore-installed PyYAML


## kolla-ansible
mkdir -p /etc/kolla
chown $USER:$USER /etc/kolla
cp -v /usr/share/kolla-ansible/ansible/inventory/* /etc/kolla/.
cp -rv /usr/share/kolla-ansible/etc_examples/kolla/* /etc/kolla/.
pip install python-openstackclient --ignore-installed pyOpenSSl

## openstack client
function install_client{
  docker run -d --name client \
  --restart always \ 
  -v /etc/kolla/admin-openrc.sh:/etc/kolla/admin-openrc.sh:ro \
  -v /usr/share/kolla-ansible/init-runonce:/init-runonce:rw \ 
  kolla/centos-binary-openstack-base:train sleep infinity
}
 
docker exec -it client bash
source /admin-openrc.sh
openstack services list

docker exec  client /bin/bash -c 'source /admin-openrc.sh && openstack services list'
