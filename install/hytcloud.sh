#!/usr/bin/env bash
NODE_BIN=/usr/bin/node
PM2_BIN=/usr/bin/pm2
PY_BIN=/opt/software/anaconda3/envs/mingdian/bin/python3

function start() {
  export PATH=$PATH:/root/.nvm/versions/node/v16.19.1/bin
  pm2 start 'pnpm serve:pro' --cwd '/opt/software/cloud-management'
  if [ -f "$PY_BIN" ]; then
    cd /opt/software/oma && nohup $PY_BIN /opt/software/oma/main.py &
  else
    cd /opt/software/oma && nohup /opt/anaconda3/envs/myenv/bin/python3 /opt/software/oma/main.py &
  fi

}
function stop() {
  export PATH=$PATH:/root/.nvm/versions/node/v16.19.1/bin
  pkill -9 python3
  pm2 stop 'pnpm serve:pro' --cwd '/opt/software/cloud-management'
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
  ps aux | grep python3
  pm2 list
  ;;
*)
  echo ''
  echo $"Usage: $0 {start|stop|status|restart|force-reload}"
  exit 2
  ;;
esac
#exit $rc
