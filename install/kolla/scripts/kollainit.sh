#!/bin/bash
# base
yum install -y python-devel libffi-devel gcc openssl-devel libselinux-python git wget vim yum-utils
#systemctl start epmd
#systemctl enable epmd
# pip update
yum -y install python-pip
cd ~/
mkdir ~/.pip
cat > ~/.pip/pip.conf << EOF 
[global]
trusted-host=mirrors.aliyun.com
index-url=https://mirrors.aliyun.com/pypi/simple/
EOF

pip install -U pip==19.3.1
pip install -U setuptools -i https://mirrors.aliyun.com/pypi/simple/
pip install --ignore-installed requests

# install docker
yum-config-manager --add-repo http://mirrors.aliyun.com/docker-ce/linux/centos/docker-ce.repo
yum install -y docker-ce-20.10.14-3.el7 docker-ce-cli-20.10.14-3.el7 containerd.io
systemctl enable docker && systemctl start docker

mkdir /etc/systemd/system/docker.service.d
tee /etc/systemd/system/docker.service.d/kolla.conf << 'EOF'
[Service]
MountFlags=shared
EOF

#修改docker国内镜像源

mkdir -p /etc/docker
cat > /etc/docker/daemon.json << 'EOF'
{
  "registry-mirrors": ["https://registry.docker-cn.com", "http://hub-mirror.c.163.com", "https://docker.mirrors.ustc.edu.cn"]
}
EOF	

#启动并自启docker
systemctl daemon-reload
systemctl restart docker
systemctl enable docker

#查看docker信息
docker info

