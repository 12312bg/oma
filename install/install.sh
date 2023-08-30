#!/usr/bin/env bash
work_path=/opt/software
mkdir -p /opt/software

function base_install_repo() {
    curl -fsSL https://rpm.nodesource.com/setup_16.x | sudo bash -
    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
    bash  Miniconda3-latest-Linux-x86_64.sh -b -p /opt/software/anaconda3
    /opt/software/anaconda3/bin/conda install python=3.10.11
    cat > /etc/yum.repos.d/mysql-community.repo << EOF
[mysql57-community]
name=MySQL 5.7 Community Server
baseurl=http://repo.mysql.com/yum/mysql-5.7-community/el/7/$basearch/
enabled=1
gpgcheck=0
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-mysql
EOF
    yum install  mysql-community-server mysql-community -y

}
function base_install() {
    yum install nodejs-16.19.1 mysql-community-server mysql-community -y
    npm install pnpm -g
    npm install  pm2 -g
    bash  Miniconda3-latest-Linux-x86_64.sh -b -p /opt/software/anaconda3
    /opt/software/anaconda3/bin/conda install python=3.10.11 -y
}
function data_init() {
    echo 'Root123!'
    cat > /etc/my.cnf << EOF
[mysqld]
datadir=/var/lib/mysql
socket=/var/lib/mysql/mysql.sock
port=3307
symbolic-links=0
[mysqld_safe]
log-error=/var/log/mariadb/mariadb.log
pid-file=/var/run/mariadb/mariadb.pid
!includedir /etc/my.cnf.d
EOF
    systemctl enable mysqld
    systemctl start mysqld
    mysql_secure_installation
    mysql -h127.0.0.1 -P3307 -pRoot123! oma < $work_path/oma/install/oma.sql
}

function app_install() {
    cd $work_path/oma && pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    cd $work_path/cloud-management && pnpm install
}

function run_init() {
    \cp $work_path/oma/install/hytcloud.service /etc/systemd/system
    \cp $work_path/oma/install/hytcloud.sh /etc/init.d/hytcloud
    chmod +x /etc/init.d/hytcloud
    systemctl daemon-reload
    systemctl enable hytcloud
    systemctl start hytcloud
}
case "$1" in
base_install_repo)
  base_install_repo
  ;;
base_install)
  echo '----base_install----'
  base_install
  ;;
data_init)
  echo '----data_init----'
  data_init
  ;;
app_install)
  echo '----app_install----'
  app_install
  ;;
run_init)
  run_init
  ;;
all)
  base_install_repo
  base_install
  data_init
  app_install
  run_init
  ;;
*)
  echo ''
  echo $"Usage: $0 {base_install_repo|base_install|data_init|app_install|run_init|all}"
  exit 2
  ;;
esac
