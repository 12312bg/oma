#!/usr/bin/env bash
work_path=/opt/software
work_python=/root/miniconda3/envs/myenv/bin
work_node=/root/.nvm/versions/node/v16.19.1/bin

function run_init() {
    \cp $work_path/oma/bin/hytcloud.service /etc/systemd/system
    \cp $work_path/oma/bin/hytcloud.sh /etc/init.d/hytcloud
    chmod +x /etc/init.d/hytcloud
    systemctl daemon-reload
    systemctl enable hytcloud
}

function data_init() {

}
function page_install() {
    yum install python-pip -y
}
function api_install() {
    cd $work_path/oma && pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    cd $work_path/cloud-management && $work_node/pnpm install
}