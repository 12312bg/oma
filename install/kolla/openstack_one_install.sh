#!/usr/bin/env bash
# echo -e "\033[33m 黄字体 \033[0m"
# echo -e "\033[34m 蓝字体 \033[0m"
# echo -e "\033[35m 红字体 \033[0m"

str01="\033[34m 外网正常 \033[0m"
str01_1="\033[35m 外网外网异常 \033[0m"
str10="\033[34m==========完成部署==========\033[0m"
kolla_path='/opt/software/oma/install/kolla'

function check() {
  ping -W 5 -c 3 www.baidu.com >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    echo -e $str01
  else
    echo -e $str01_1
    exit 1
  fi
  vgscan | grep cinder-volumes >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    echo 'vg cinder-volumes'
  else
    echo -e "缺少cinder-volumes vg"
    exit 1
  fi
}

function base_install() {
  yum install epel-release -y
  yum install -y python-devel libffi-devel gcc openssl-devel libselinux-python git wget vim yum-utils python-pip ansible
  if ! grep -q "ask_pass  =  False" /etc/ansible/ansible.cfg; then
    sed -i '/\[defaults\]/a ask_pass  =  False' /etc/ansible/ansible.cfg
  fi
  if ! grep -q "host_key_checking  =  False" /etc/ansible/ansible.cfg; then
    sed -i '/\[defaults\]/a host_key_checking  =  False' /etc/ansible/ansible.cfg
  fi

}

function koll_install() {
  mkdir ~/.pip
  cat >~/.pip/pip.conf <<EOF
[global]
trusted-host=mirrors.aliyun.com
index-url=https://mirrors.aliyun.com/pypi/simple/
EOF
  pip install -U pip==19.3.1
  pip install -U setuptools
  pip install --ignore-installed requests
  pip install pbr
  pip install 'ansible==2.9.18'
  pip install kolla-ansible==9.3.2 --ignore-installed PyYAML
}

function docker_install() {
  yum-config-manager --add-repo http://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo
  yum install -y docker-ce-20.10.14-3.el7 docker-ce-cli-20.10.14.el7 containerd.io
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
function openstack_update() {
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml upgrade
}
function nova_install() {
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml bootstrap-servers
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml prechecks
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml pull
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy -t neutron
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy -t cinder
  kolla-ansible -i $kolla_path/multinode --configdir $kolla_path --passwords $kolla_path/passwords.yml deploy -t nova
}

function openstack_client() {
  if [ -f "$kolla_path/admin-openrc.sh" ]; then
    docker run -d --name client \
      --restart always \
      -v /etc/kolla/:/etc/kolla/ \
      -v $kolla_path/admin-openrc.sh:/admin-openrc.sh:ro \
      -v $kolla_path/scripts/init-runonce.sh:/init-runonce.sh:rw \
      kolla/centos-binary-openstack-base:train sleep infinity
    docker exec -it client bash /init-runonce.sh
  else
    echo -e ''
  fi
  docker restart cinder_volume
}
case "$1" in
check)
  echo '----check----'
  check
  ;;
base_install)
  echo '----base_install----'
  base_install
  echo -e "\033[34m 基础包安装成功 \033[0m"
  ;;
koll_install)
  echo '----kolla_install----'
  koll_install
  echo -e "\033[34m kolla装成功 \033[0m"
  ;;
docker_install)
  docker_install
  echo -e "\033[34m docker安装成功 \033[0m"
  ;;
base_os_one)
  base_os_one
  ;;
openstack_install)
  openstack_install
  echo -e "\033[34m openstack安装成功 \033[0m"
  ;;
openstack_client)
  openstack_client
  echo -e "\033[34m openstack客户端安装成功 \033[0m"
  ;;
openstack_reconfigure)
  openstack_update
  ;;
nova_install)
  nova_install
  ;;
all)
  check
  base_install
  if [ $? -eq 0 ]; then
    echo -e "\033[34m 基础包安装成功 \033[0m"
  else
    echo -e "\033[35m 基础包安装失败 \033[0m"
    exit 111
  fi

  koll_install
  if [ $? -eq 0 ]; then
    echo -e "\033[34m kolla装成功 \033[0m"
  else
    echo -e "\033[35m kolla装失败 \033[0m"
    exit 111
  fi

  docker_install
  if [ $? -eq 0 ]; then
    echo -e "\033[34m docker安装成功 \033[0m"
  else
    echo -e "\033[35m docker安装失败 \033[0m"
    exit 111
  fi
  openstack_base_init
  openstack_install
  if [ $? -eq 0 ]; then
    echo -e "\033[34m openstack安装成功 \033[0m"
  else
    echo -e "\033[35m openstack安装失败 \033[0m"
    exit 111
  fi

  openstack_client
  if [ $? -eq 0 ]; then
    echo -e "\033[34m openstack客户端安装成功 \033[0m"
  else
    echo -e "\033[34m openstack客户端安装失败 \033[0m"
    exit 111
  fi
  echo -e $str10
  ;;
*)
  echo ''
  echo $"Usage: $0 {base_os_one|check|base_install|koll_install|docker_install|openstack_install|openstack_client|all|openstack_reconfigure|nova_install}"
  exit 2
  ;;
esac
