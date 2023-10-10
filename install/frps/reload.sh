#!/usr/bin/env bash

root_dir=/opt/software
source_dir=/opt/software/oma/install/frps/frp

function reload_frps() {
    systemctl reload frps
}
reload_frps