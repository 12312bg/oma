#!/usr/bin/env bash

cd /opt/software/oma
nohup /root/miniconda3/envs/myenv/bin/python3 /opt/software/oma/main.py &
pm2 start 'pnpm dev' --cwd '/opt/software/cloud-management'