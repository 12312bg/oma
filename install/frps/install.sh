#!/usr/bin/env bash

root_dir=/opt/software
source_dir=/opt/software/oma/install/frps/frp

function install_frps() {
    \cp -r $source_dir  $root_dir
    \cp -r $source_dir/frps /usr/bin/frps
    \cp -r $source_dir/systemd/frps.service /etc/systemd/system
    chmod +x /usr/bin/frps
    systemctl enable frps
    systemctl start frps
}

function install_frpc() {
    mkdir -p /etc/frp
    \cp -r $source_dir  $root_dir
    \cp -r $source_dir/frpc /usr/bin/frpc
    \cp -r $source_dir/frpc.ini /etc/frp/frpc.ini
    \cp -r $source_dir/systemd/frpc.service /etc/systemd/system
    chmod +x /usr/bin/frpc
    systemctl enable frpc
    systemctl start frpc
}
install_frps