# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  sshclient.py
@time   :  2023/9/22  17:21
@version:  1.0
@Desc   :  None
"""
import paramiko


def ssh_execute_command(hostname, username, password, command, port=22):
    # 创建SSH客户端对象
    client = paramiko.SSHClient()
    # 允许连接到没有保存在本地known_hosts文件中的主机
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(hostname, username=username, password=password, port=port, timeout=10)
        # 执行命令
        stdin, stdout, stderr = client.exec_command(command)
        exit_status = stdout.channel.recv_exit_status()
        output = stdout.read()
        error = stderr.read()
        client.close()
        return output.decode(), error.decode(), exit_status
    except paramiko.AuthenticationException:
        return False, "主机认证失败，请检查用户名和密码。", 1
    except paramiko.SSHException as ssh_exception:
        return False, f"SSH连接错误,请检查用户名和密码", 1
    except Exception as e:
        print(e)
        return False, '主机登录失败,请检查用户名和密码', 1
    finally:
        # 关闭SSH连接
        client.close()
