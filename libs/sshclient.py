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
        # 连接远程服务器
        client.connect(hostname, username=username, password=password, port=port)
        # 执行命令
        stdin, stdout, stderr = client.exec_command(command)
        # 获取命令执行结果
        output = stdout.read()
        error = stderr.read()
        # 打印执行结果

        print(output.decode())  # 输出命令执行结果
        print(error.decode())  # 输出错误信息
        client.close()
        return output.decode(), error.decode()
    except paramiko.AuthenticationException:
        print("认证失败，请检查用户名和密码。")
        return False, "主机认证失败，请检查用户名和密码。"
    except paramiko.SSHException as ssh_exception:
        print(f"SSH连接错误：{ssh_exception}")
        return False, f"SSH连接错误：{ssh_exception}"
    except Exception as e:
        print(e)
        client.close()
        return False, '主机测试登录失败'
    finally:
        # 关闭SSH连接
        client.close()
