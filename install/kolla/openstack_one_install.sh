#!/usr/bin/env bash
# echo -e "\033[33m 黄字体 \033[0m"
# echo -e "\033[34m 蓝字体 \033[0m"
# echo -e "\033[35m 红字体 \033[0m"
function success() {
    echo -e "\033[34m $1 \033[0m"
}
function error() {
    echo -e "\033[35m $1 \033[0m"
}
function warning() {
    echo -e "\033[33m $1 \033[0m"
}
kolla_path='/opt/software/oma/install/kolla'

function check() {
  systemctl stop firewalld
  systemctl disable firewalld
  systemctl stop NetworkManager
  systemctl disable NetworkManager
  ping -W 5 -c 3 www.baidu.com >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    success "外网 === OK^OK ==="
  else
    error  "外网异常=== ERR^ERR ==="
    exit 1
  fi
  vgscan | grep cinder-volumes >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    success 'lvm存储 cinder-volumes === OK^OK ==='
  else
    echo -e "缺少cinder-volumes vg === ERR^ERR ==="
    exit 1
  fi
}

function base_install() {
  yum install epel-release -y
  yum install -y python-devel libffi-devel gcc openssl-devel libselinux-python git wget vim yum-utils python-pip ansible
  yum install -y centos-release-openstack-train
  sed -i s/mirror.centos.org/vault.centos.org/g /etc/yum.repos.d/*.repo
  sed -i s/^#.*baseurl=http/baseurl=http/g /etc/yum.repos.d/*.repo
  sed -i s/^mirrorlist=http/#mirrorlist=http/g /etc/yum.repos.d/*.repo 
  yum install -y python-openstackclient openstack-utils
  if ! grep -q "ask_pass  =  False" /etc/ansible/ansible.cfg; then
    sed -i '/\[defaults\]/a ask_pass  =  False' /etc/ansible/ansible.cfg
  fi
  if ! grep -q "host_key_checking  =  False" /etc/ansible/ansible.cfg; then
    sed -i '/\[defaults\]/a host_key_checking  =  False' /etc/ansible/ansible.cfg
  fi
  rm -rf $kolla_path/admin-openrc.sh >/dev/null 2>&1
}

function kolla_install() {
  source_url=https://mirrors.aliyun.com/pypi/simple/
  pip install -U pip==19.3.1 -i $source_url
  pip install -U setuptools -i $source_url
  pip install --ignore-installed requests -i $source_url
  pip install pbr -i $source_url
  pip install 'ansible==2.9.18' -i $source_url
  pip install kolla-ansible==9.3.2 --ignore-installed PyYAML -i $source_url
}

function docker_install() {
  yum-config-manager --add-repo http://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo
  yum install -y docker-ce-20.10.14-3.el7 docker-ce-cli-20.10.14-3.el7 containerd.io
  systemctl enable docker && systemctl start docker
  mkdir /etc/systemd/system/docker.service.d
  tee /etc/systemd/system/docker.service.d/kolla.conf <<EOF
[Service]
MountFlags=shared
EOF
  systemctl daemon-reload
  systemctl restart docker
  systemctl enable docker
}
function base_os_one() {
  interface=$(ip -o -4 route show | grep eno1 | awk '{print $5}')
  ip_address=$(ip -4 addr show eno1 | grep -oP '(?<=inet\s)\d+(\.\d+){3}')
  cat /etc/hosts | grep $ip_address
  if [ $? -eq 0 ]; then
    echo -e "$ip_address"
  else
    echo $ip_address openstack01 >>/etc/hosts
  fi
  vgscan | grep cinder-volumes
  if [ $? -eq 0 ]; then
    echo 'vg cinder-volumes'
  else
    disk="/dev/nvme0n1"
    echo -e "n\np\n4\n\n\nw" | fdisk "$disk"
    pvcreate "${disk}p4"
    vgcreate cinder-volumes "${disk}p4"
  fi
  partprobe
}
function openstack_base_init() {
  ansible-playbook -i /opt/software/oma/install/kolla/multinode /opt/software/oma/install/kolla/scripts/openstack_init.yml  --limit '!localhost'
}
function openstack_install() {
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml bootstrap-servers
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml prechecks
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml pull
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml post-deploy
}
function kolla_install_deploy() {
  rm -rf $kolla_path/admin-openrc.sh >/dev/null 2>&1
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml post-deploy
}
function openstack_update() {
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml upgrade
}
function nova_install() {
  ansible-playbook -i /opt/software/oma/install/kolla/multinode /opt/software/oma/install/kolla/scripts/openstack_init.yml  --limit '!localhost'
  ansible-playbook -i /opt/software/oma/install/kolla/multinode /opt/software/oma/install/kolla/scripts/vg_create.yml  --limit '!localhost'
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml bootstrap-servers
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml prechecks
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml pull
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml post-deploy
  ansible-playbook -i /opt/software/oma/install/kolla/multinode /opt/software/oma/install/kolla/scripts/openstack_end.yml  --limit '!localhost'
}
function post_deploy() {
    kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml post-deploy
}
function openstack_init() {
    yum install -y python-openstackclient openstack-utils
    \cp $kolla_path/admin-openrc.sh /
    bash $kolla_path/scripts/init-runonce.sh
    docker restart nova_libvirt
    docker restart cinder_volume
}
function openstack_client() {
  if [ -f "$kolla_path/admin-openrc.sh" ]; then
    docker rm -f openstack_client > /dev/null 2>&1
    docker run -d --name openstack_client \
      --restart always \
      -v /etc/kolla/:/etc/kolla/ \
      -v $kolla_path/admin-openrc.sh:/admin-openrc.sh:ro \
      -v $kolla_path/scripts/init-runonce.sh:/init-runonce.sh:rw \
      kolla/centos-binary-openstack-base:train sleep infinity
    docker exec -it openstack_client bash /init-runonce.sh
  else
    success '_-_'
  fi
  docker restart cinder_volume
  docker restart nova_libvirt
}
case "$1" in
check)
  success '----check----'
  check
  ;;
base_install)
  success '----base_install----'
  base_install
  success  "基础包安装成功"
  ;;
kolla_install)
  success '----kolla_install----'
  kolla_install
  success " kolla工具装成功"
  ;;
docker_install)
  docker_install
  success "docker安装成功"
  ;;
base_os_one)
  base_os_one
  ;;
openstack_install)
  openstack_install
  success "openstack安装成功"
  ;;
kolla_install_deploy)
  kolla_install_deploy
  ;;
openstack_init)
  openstack_init
  ;;
post_deploy)
  post_deploy
  ;;
openstack_client)
  openstack_client
  success "openstack客户端安装成功"
  ;;
openstack_reconfigure)
  openstack_update
  openstack_init
  ;;
nova_install)
  nova_install
  ;;
all)
  check
  base_install
  if [ $? -eq 0 ]; then
    success "基础包安装成功"
  else
    warning "基础包安装失败"
    exit 111
  fi

  kolla_install
  if [ $? -eq 0 ]; then
    success  "kolla工具装成功"
  else
    warning "kolla工具装失败"
    exit 111
  fi

  docker_install
  if [ $? -eq 0 ]; then
    success "docker安装成功"
  else
    warning "docker安装失败"
    exit 111
  fi
  openstack_base_init
  openstack_install
  if [ $? -eq 0 ]; then
    success "openstack安装成功"
  else
    warning "openstack安装失败"
    exit 111
  fi

  openstack_client
  if [ $? -eq 0 ]; then
    success "openstack客户端安装成功"
  else
    warning  "openstack客户端安装失败"
    exit 111
  fi
  success "完成部署 ===OK^^OK==="
  ;;
*)
  echo ''
  success $"Usage: $0
  1.base_os_one
  2.check
  3.base_install
  4.kolla_install
  5.docker_install
  6.openstack_install
  7.openstack_init
  8.openstack_client
  9.all
  10.openstack_reconfigure
  11.nova_install
  12.kolla_install_deploy"
  exit 2
  ;;
esac
