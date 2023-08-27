#!/usr/bin/env bash
NODE_BIN=/root/.nvm/versions/node/v16.19.1/bin/node
PM2_BIN=/root/.nvm/versions/node/v16.19.1/bin/pm2
function start() {
  PATH=$PATH:/root/.nvm/versions/node/v16.19.1/bin
  pm2 start 'pnpm serve:pro' --cwd '/opt/software/cloud-management'
  cd /opt/software/oma && nohup /root/miniconda3/envs/myenv/bin/python3 /opt/software/oma/main.py &
}
function stop() {
    PATH=$PATH:/root/.nvm/versions/node/v16.19.1/bin
    pkill -9 python3
    $PM2_BIN stop 'pnpm serve:pro' --cwd '/opt/software/cloud-management'
}
case "$1" in
start)
  echo '----start----'
  start
  ;;
stop)
  echo '----stop----'
  stop
  ;;
restart)
  echo '----restart----'
  start
  stop
  ;;
status)
  ps aux |grep python3
  pm2 list
  ;;
*)
  echo ''
  echo $"Usage: $0 {start|stop|status|restart|force-reload}"
    exit 2
esac
#exit $rc
