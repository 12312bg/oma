#!/usr/bin/env bash
PATH=$PATH:/root/.nvm/versions/node/v16.19.1/bin
cd /opt/software/oma
nohup /root/miniconda3/envs/myenv/bin/python3 /opt/software/oma/main.py &
pm2 start 'pnpm dev' --cwd '/opt/software/cloud-management'

case "$1" in
start)
  echo '----start----'
  ;;
stop)
  echo '----start----'
  ;;
restart)
  echo '----start----'
  ;;
*)