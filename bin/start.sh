#!/usr/bin/env bash
export PATH=/opt/anaconda3/bin/python3:/root/.nvm/versions/node/v16.19.1/bin:/opt/software/anaconda3/bin:/opt/anaconda3/envs/myenv/bin/python3:$PATH
cd /opt/software/oma
which python3
nohup python3 /opt/software/oma/main.py &
pm2 start 'pnpm dev' --cwd '/opt/software/cloud-management'