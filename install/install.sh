#!/usr/bin/env bash
work_path=/opt/software
mkdir -p /opt/software
python_bin=/opt/software/anaconda3/bin/python
function success() {
    echo -e "\033[34m $1 \033[0m"
}
function error() {
    echo -e "\033[35m $1 \033[0m"
}
function warning() {
    echo -e "\033[33m $1 \033[0m"
}
function base_install_os() {
  success '0.===============Yum os install==============='
  systemctl stop NetworkManager
  systemctl disable NetworkManager
  setenforce 0
  \cp -r $work_path/oma/install/config/hyt_limit.conf  /etc/security/limits.d/
  yum install epel-release -y >/dev/null
  yum install -y python-devel libffi-devel gcc openssl-devel lvm2 libselinux-python git wget vim yum-utils python-pip ansible  >/dev/null
  success '0.===============Yum os install==============='
}
function base_install_repo() {
  success '1.===============Yum repo install==============='
  \cp -r $work_path/oma/install/repos/nodejs16.repo  /etc/yum.repos.d/
  \cp -r $work_path/oma/install/repos/mysql-community.repo  /etc/yum.repos.d/
  yum clean all
  success '1.===============Yum repo install==============='
}
function base_install_docker() {
  success '2.===============docker_install start ==============='
  yum-config-manager --add-repo http://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo
  yum install -y docker-ce-20.10.14-3.el7 docker-ce-cli-20.10.14-3.el7 containerd.io
  systemctl enable docker && systemctl start docker
  systemctl daemon-reload
  systemctl restart docker
  systemctl enable docker
  success '2.===============docker_install end==============='
}

function app_install_base() {
  success '3.===============App install Base start==============='
  which /usr/bin/node >/dev/null 2>&1
  if [ $? -eq 0 ];then
    success 'node ===OK^^OK==='
  else
    yum install nodejs-16.19.1 -y
  fi
  npm config set registry https://registry.npmmirror.com

  which /usr/bin/pnpm >/dev/null 2>&1
  if [ $? -eq 0 ];then
    success 'pnpm ===OK^^OK==='
  else
    npm install pnpm@8.11.0 -g
  fi
  which /usr/bin/pm2 >/dev/null 2>&1
  if [ $? -eq 0 ];then
    success 'pm2 ===OK^^OK==='
  else
    npm install pm2@5.3.1 -g
  fi
  pnpm config set registry https://registry.npmmirror.com
  if [ -d "/opt/software/anaconda3" ]; then
    success '1.===============anaconda3 已部署==============='
  else
    success '1.===============anaconda3 install start================='
    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh --no-check-certificate
    bash Miniconda3-latest-Linux-x86_64.sh -b -p /opt/software/anaconda3
    /opt/software/anaconda3/bin/conda install python=3.10.11 -y
    success '1.===============anaconda3 install end==================='
  fi
  success '3.===============App install Base end==============='
}
function app_mysql_init() {
  success '4.===============Data init start==============='
  yum install mysql-community-server -y
  mysql -h127.0.0.1 -P3307 -pRoot123! -e 'use oma;show tables;' >/dev/null
  if [ $? -eq 0 ];then
    success '4.===============Data init 已初始化==============='
  else
    \cp -r $work_path/oma/install/config/my.cnf  /etc/
    systemctl enable mysqld
    systemctl start mysqld
    password_str=$(grep 'temporary password' /var/log/mysqld.log | awk '{print $11}'| tail -1)
    mysqladmin -uroot -P3307 -p$password_str password "Root123!"
    mysql -h127.0.0.1 -P3307 -pRoot123! -e "CREATE DATABASE oma CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
    mysql -h127.0.0.1 -P3307 -pRoot123! oma <$work_path/oma/install/oma.sql
    success '4.===============Data init end==============='
  fi
}

function app_install_source() {
  success '5.===============App install start==============='
  cd $work_path/oma && /opt/software/anaconda3/bin/pip3 install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
  cd $work_path/cloud-management && rm -rf node_modules && pnpm install
  success '5,===============App install end================='
}

function app_run_init() {
  success '6.=============== init app start ==============='
  \cp $work_path/oma/install/hytcloud.service /etc/systemd/system
  \cp $work_path/oma/install/hytcloud.sh /etc/init.d/hytcloud
  chmod +x /etc/init.d/hytcloud
  systemctl daemon-reload
  systemctl enable hytcloud
  systemctl start hytcloud
  systemctl restart hytcloud
  echo "*/20 * * * * curl -X POST -d '' http://127.0.0.1:8866/api/v1/rsync/update" | crontab -
  success '6.=============== init app  end ==============='
}
function app_install_frps() {
  success '7.=============== Frps install start ==============='
  source_dir=/opt/software/oma/install/frps/frp
  systemctl stop frps
  \cp -r $source_dir $work_path
  \cp -r $source_dir/frpserver /usr/bin/
  \cp -r $source_dir/systemd/frps.service /etc/systemd/system
  chmod +x /usr/bin/frpserver
  systemctl enable frps
  systemctl start frps
  success '7.=============== Frps install end =================='
}
function app_install_prometheus() {
  success '8.===============install_prometheus start ==============='
  docker ps --all |grep hyt_prometheus >/dev/null
  if [ $? -eq 0 ];then
    docker restart hyt_prometheus
    success '8.===============install_prometheus start ==============='
  else
    mkdir -p $work_path/data/prometheus/
    \cp -r $work_path/oma/install/prometheus/* $work_path/data/prometheus/
    mkdir -p /opt/software/data/prometheus/
    docker run -d --net=host --name hyt_prometheus \
      --restart=always \
      -v /opt/software/data/prometheus/:/data \
      -v /opt/software/data/prometheus/prometheus.yml:/data/prometheus.yml \
      -v /etc/localtime:/etc/localtime:ro \
      prom/prometheus \
      --config.file=/data/prometheus.yml \
      --web.enable-lifecycle \
      --storage.tsdb.retention=30d
    docker restart hyt_prometheus
    success '8.===============install_prometheus end ==============='
  fi
}

function app_install_node_exporter() {
  success '9.===============install_node_exporter==============='
  docker ps --all |grep hyt_node_exporter >/dev/null
  if [ $? -eq 0 ];then
    docker start hyt_node_exporter
    success '9.===============install_node_exporter 已部署==============='
  else
    docker run -ti -d --net=host --name hyt_node_exporter --restart=always -v /etc/localtime:/etc/localtime:ro  prom/node-exporter
    success '9.===============install_node_exporter==============='
  fi
}
function app_install_kvm_exporter() {
  success '10.===============install_kvm_exporter start==============='
  docker ps --all |grep hyt_kvm_exporter >/dev/null
  if [ $? -eq 0 ];then
    docker start hyt_kvm_exporter
    success '10.===============install_kvm_exporter 已部署==============='
  else
    if [ -f "$work_path/oma/install/prometheus/kvm_exporter_image.tar" ];then
      docker load -i $work_path/oma/install/prometheus/kvm_exporter_image.tar
      docker run -ti -d --net=host --name hyt_kvm_exporter --restart=always -v /etc/localtime:/etc/localtime:ro kvm_exporter:v2
      success '10.===============install_kvm_exporter end================='
    else
      error '10.===============kvm_exporter_image.tar 不存在================='
    fi
  fi
}


function app_mysql_update() {
  success '11.===============mysql_update start================='
  cd $work_path/oma/install/updates
  $python_bin $work_path/oma/install/updates/update_sql.py
  $python_bin $work_path/oma/bin/update_sql.py
  success '11.===============mysql_update end================='
}
function reset_mysql_table() {
  success '12.===============mysql_init start================='
  mysql -h127.0.0.1 -P3307 -pRoot123! oma <$work_path/oma/install/oma.sql
  success '12.===============mysql_init end================='
}

function check_server() {
  docker ps | grep hyt_prometheus >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    success 'prometheus 服务 === OK^OK === install_prometheus'
  else
    warning 'prometheus 服务 === ERROR === install_prometheus'
    docker start hyt_prometheus > /dev/null 2>&1
  fi
  docker ps  |grep hyt_node_exporter >/dev/null 2>&1
  if [ $? -eq 0 ]; then
    success 'prometheus node exporter 服务 === OK^OK === install_node_exporter'
  else
    warning 'prometheus node exporter 服务 === ERROR === install_node_exporter'
    docker start hyt_node_exporter > /dev/null 2>&1
  fi
  docker ps  |grep hyt_kvm_exporter > /dev/null 2>&1
  if [ $? -eq 0 ]; then
    success 'prometheus kvm exporter 服务 === OK^OK === install_kvm_exporter'
  else
    warning 'prometheus kvm exporter 服务 === ERROR === install_kvm_exporter'
    docker start hyt_kvm_exporter > /dev/null 2>&1
  fi
  netstat -antulp|grep 7000|grep frps > /dev/null 2>&1
  if [ $? -eq 0 ]; then
    success 'frpserver 服务 === OK^OK === install_frps'
  else
    warning 'frpserver 服务 === ERROR === install_frps'
    app_install_frps
  fi
}

case "$1" in
base_install_repo|1)
  base_install_repo
  ;;
base_install|2)
  base_install_os
  base_install_repo
  base_install_docker
  app_install_base
  ;;
app_run_init|5)
  base_install_repo
  app_run_init
  ;;
app_install)
  base_install_repo
  app_install_base
  ;;
run_init)
  app_run_init
  ;;
install_frps|6)
  app_install_frps
  ;;
mysql_init|3)
  app_mysql_init
  ;;
mysql_update|12)
  app_mysql_update
  check_server
  ;;
install_prometheus|7)
  app_install_prometheus
  ;;
install_node_exporter|8)
  app_install_node_exporter
  ;;
install_kvm_exporter|9)
  app_install_kvm_exporter
  ;;
check_update|11)
  app_mysql_update
  check_server
  app_install_source
  app_install_kvm_exporter
  ;;
all|10)
  base_install_os
  base_install_repo
  base_install_docker
  app_install_base
  app_mysql_init
  app_install_source
  app_run_init
  app_install_frps
  app_install_prometheus
  app_install_node_exporter
  app_install_kvm_exporter
  ;;
reset_mysql_table|13)
  reset_mysql_table
  ;;
check_server|14)
  check_server
  ;;
*)
  success $"Usage: $0
  1.base_install_repo
  2.base_install
  3.mysql_init
  4.app_install
  5.app_run_init
  6.install_frps
  7.install_prometheus
  8.install_node_exporter
  9.install_kvm_exporter
  10.all
  11.check_update
  12.mysql_update
  13.reset_mysql_table
  14.check_server"
  exit 2
  ;;
esac
