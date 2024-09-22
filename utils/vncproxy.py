# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/4/16 17:46
@Function: 
@version :  1.0
@Desc    :  None
"""
from twisted.internet import reactor
from twisted.internet.protocol import Protocol, Factory, ClientFactory

# 定义VNC服务器的IP和端口
VNC_HOST = '172.24.1.150'
VNC_PORT = 5900

# 定义代理服务器的IP和端口
PROXY_HOST = '0.0.0.0'
PROXY_PORT = 8886


class VNCProxyProtocol(Protocol):
    def __init__(self):
        self.vnc_client = None
        self.vnc_server = None

    def connectionMade(self):
        # 创建与VNC服务器的连接
        # user_agent = self.transport.getPeer()
        # print(user_agent)
        factory = ClientFactory()
        factory.protocol = VNCServerProtocol
        factory.server = self
        # 用户认证,通过不同的用户连接到不同的vnc
        reactor.connectTCP(VNC_HOST, VNC_PORT, factory)

    def dataReceived(self, data):
        # 将客户端数据转发给VNC服务器
        if self.vnc_server:
            self.vnc_server.transport.write(data)

    def forwardVNCServerData(self, data):
        # 将VNC服务器数据转发给客户端
        self.transport.write(data)


class VNCServerProtocol(Protocol):
    def connectionMade(self):
        # 与VNC服务器建立连接后，将其与代理服务器的连接关联起来
        self.factory.server.vnc_server = self

    def dataReceived(self, data):
        # 将VNC服务器数据转发给代理服务器
        self.factory.server.forwardVNCServerData(data)


class VNCProxyFactory(Factory):
    def buildProtocol(self, addr):
        return VNCProxyProtocol()


# 启动代理服务器
reactor.listenTCP(PROXY_PORT, VNCProxyFactory(), interface=PROXY_HOST)
print('VNC代理服务器已启动，监听在代理服务器IP和端口')
# 启动Twisted事件循环
reactor.run()
