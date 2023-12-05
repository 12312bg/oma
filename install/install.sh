#!/usr/bin/env bash
work_path=/opt/software
mkdir -p /opt/software
python_bin=/opt/software/anaconda3/bin/python

function base_install_repo() {
  echo '=======Yum repo install======='
  #    curl -fsSL https://rpm.nodesource.com/setup_16.x | sudo bash -
  cat >/etc/yum.repos.d/nodejs16.repo <<EOF
[nodesource]
name=Node.js Packages for Enterprise Linux 7 - \$basearch
baseurl=https://rpm.nodesource.com/pub_16.x/el/7/\$basearch
failovermethod=priority
enabled=1
gpgcheck=0
gpgkey=file:///etc/pki/rpm-gpg/NODESOURCE-GPG-SIGNING-KEY-EL
EOF
  if [ -d "/opt/software/anaconda3" ]; then
    echo ''
  else
    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
    bash Miniconda3-latest-Linux-x86_64.sh -b -p /opt/software/anaconda3
    /opt/software/anaconda3/bin/conda install python=3.10.11
  fi
  cat >/etc/yum.repos.d/mysql-community.repo <<EOF
[mysql57-community]
name=MySQL 5.7 Community Server
baseurl=http://repo.mysql.com/yum/mysql-5.7-community/el/7/\$basearch/
enabled=1
gpgcheck=0
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-mysql
EOF
}
function base_install() {
  echo '=======Base install======='
  yum install nodejs-16.19.1 mysql-community-server -y
  npm install pnpm -g
  npm install pm2 -g
  bash Miniconda3-latest-Linux-x86_64.sh -b -p /opt/software/anaconda3
  /opt/software/anaconda3/bin/conda install python=3.10.11 -y
}
function data_init() {
  echo '=======Data init======='
  echo 'Root123!'
  cat >/etc/my.cnf <<EOF
[mysqld]
datadir=/var/lib/mysql
socket=/var/lib/mysql/mysql.sock
port=3307
symbolic-links=0
log-error=/var/log/mysqld.log
pid-file=/var/run/mysqld/mysqld.pid
!includedir /etc/my.cnf.d
EOF
  systemctl enable mysqld
  systemctl start mysqld
  password_str=$(grep 'temporary password' /var/log/mysqld.log | awk '{print $11}')
  mysqladmin -uroot -P3307 -p$password_str password "Root123!"
  mysql -h127.0.0.1 -P3307 -pRoot123! -e "CREATE DATABASE oma CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
  mysql -h127.0.0.1 -P3307 -pRoot123! oma <$work_path/oma/install/oma.sql
  echo -e '数据库初始化完成'
}

function app_install() {
  echo '=======App install======='
  cd $work_path/oma && /opt/software/anaconda3/bin/pip3 install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
  npm config set registry https://registry.npm.taobao.org/
  cd $work_path/cloud-management && rm -rf node_modules && pnpm install
}

function run_init() {
  echo '=======init install======='
  \cp $work_path/oma/install/hytcloud.service /etc/systemd/system
  \cp $work_path/oma/install/hytcloud.sh /etc/init.d/hytcloud
  chmod +x /etc/init.d/hytcloud
  systemctl daemon-reload
  systemctl enable hytcloud
  systemctl start hytcloud
  systemctl restart hytcloud
  echo "*/20 * * * * curl -X POST -d '' http://127.0.0.1:8866/api/v1/rsync/update" | crontab -
}
function install_frps() {
  echo '=======Frps install======='
  source_dir=/opt/software/oma/install/frps/frp
  \cp -r $source_dir $work_path
  \cp -r $source_dir/frpserver /usr/bin/frps
  \cp -r $source_dir/systemd/frps.service /etc/systemd/system
  chmod +x /usr/bin/frpserver
  systemctl enable frps
  systemctl start frps
}
function install_prometheus() {
  mkdir -p $work_path/data/prometheus/
  \cp -r $work_path/oma/install/prometheus/* $work_path/data/prometheus/
  mkdir -p /opt/software/data/prometheus/
  docker run -d --net=host --name prometheus \
    --restart=always \
    -v /opt/software/data/prometheus/:/data \
    -v /opt/software/data/prometheus/prometheus.yml:/data/prometheus.yml \
    prom/prometheus \
    --config.file=/data/prometheus.yml \
    --web.enable-lifecycle \
    --storage.tsdb.retention=30d
  docker restart prometheus
}

function install_node_exporter() {
  docker run -ti -d --net=host --name node_exporter --restart=always prom/node-exporter
}
function install_kvm_exporter() {
  docker load -i $work_path/oma/install/prometheus/kvm_exporter_image.tar
  docker run -ti -d --net=host --name kvm_exporter --restart=always kvm_exporter:v2
}


function mysql_update() {
  echo '=======Update MySQL======='
  cd $work_path/oma/install/updates/
  $python_bin $work_path/oma/install/updates/update_sql.py
}
function mysql_init() {
  echo '=======Update MySQL======='
  mysql -h127.0.0.1 -P3307 -pRoot123! oma <$work_path/oma/install/update.sql
}

function check_server() {
  docker ps | grep prometheus
  if [ $? -eq 0 ]; then
    echo ''
  else
    install_prometheus
    install_node_exporter
  fi
  install_frps
}

case "$1" in
base_install_repo)
  base_install_repo
  ;;
base_install)
  base_install
  ;;
data_init)
  data_init
  ;;
app_install)
  app_install
  ;;
run_init)
  run_init
  ;;
install_frps)
  install_frps
  ;;
mysql_init)
  mysql_init
  ;;
mysql_update)
  mysql_update
  check_server
  ;;
install_prometheus)
  install_prometheus
  ;;
install_node_exporter)
  install_node_exporter
  ;;
install_kvm_exporter)
  install_kvm_exporter
  ;;
check_update)
  mysql_update
  check_server
  app_install
  install_kvm_exporter
  ;;
node_install)
  install_node_exporter
  install_kvm_exporter
  ;;
all)
  base_install_repo
  base_install
  data_init
  app_install
  run_init
  install_frps
  install_prometheus
  install_node_exporter
  install_kvm_exporter
  ;;
*)
  echo ''
  echo $"Usage: $0 {base_install_repo|base_install|data_init|app_install|run_init|install_frps|check_update|mysql_update|install_kvm_exporter|install_prometheus|install_node_exporter|all}"
  exit 2
  ;;
esac
