# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/4/15 19:05
@Function: 
@version :  1.0
@Desc    :  None
"""
import socket
import threading

# 定义代理服务器的IP和端口
PROXY_HOST = '172.24.1.150'
PROXY_PORT = 5900

# 定义不同用户代理对应的IP地址
USER_AGENTS = {
    'user1': 5900,
    'user2': 5901,
    'user3': 5902
}


def handle_client(client_socket):
    while True:
        # 接收客户端请求数据

        request = client_socket.recv(4096)
        # 获取用户代理
        user_agent = get_user_agent(request.decode())

        # 根据用户代理选择相应的IP
        if user_agent in USER_AGENTS:
            ip = USER_AGENTS[user_agent]
        else:
            ip = '默认IP'

        # 连接代理服务器
        proxy_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            proxy_socket.connect((PROXY_HOST, PROXY_PORT))

            # 发送客户端请求数据到代理服务器
            proxy_socket.sendall(request)

            # 接收代理服务器响应数据
            response = proxy_socket.recv(4096)

            # 将响应数据发送回客户端
            client_socket.sendall(response)
        except BrokenPipeError:
            # 关闭连接
            proxy_socket.close()
            client_socket.close()
            print('客户端关闭')
            break
    # client_socket.close()


def get_user_agent(request):
    # 从请求中解析出用户代理
    print(request)
    headers = request.split('\r\n')
    for header in headers:
        if header.startswith('User-Agent:'):
            return header.split(': ')[1]
    return None


def start_proxy_server():
    # 创建套接字
    try:
        local_port = 8887
        local_ip = '0.0.0.0'
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((local_ip, local_port))
        server_socket.listen(5)
        print(f'代理服务器已启动，监听在本地{local_ip}:{local_port}')
        while True:
            client_socket, addr = server_socket.accept()
            print('与客户端建立连接：', addr)
            # 创建新线程处理客户端请求
            client_thread = threading.Thread(target=handle_client, args=(client_socket,))
            client_thread.start()
    except KeyboardInterrupt:
        print('代理服务关闭')


start_proxy_server()
