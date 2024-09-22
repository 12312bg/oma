# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/4/16 18:55
@Function: 
@version :  1.0
@Desc    :  None
"""
from twisted.internet import reactor
from twisted.internet.protocol import Protocol, Factory

# 定义SPICE服务器的IP和端口
SPICE_HOST = '172.24.1.150'
SPICE_PORT = 5901

# 定义代理服务器的IP和端口
PROXY_HOST = '172.24.1.42'
PROXY_PORT = 8885


class SPICEProxyProtocol(Protocol):
    def __init__(self):
        self.spice_client = None
        self.spice_server = None

    def connectionMade(self):
        # 创建与SPICE服务器的连接
        from twisted.internet import reactor
        from twisted.internet.protocol import ClientFactory

        factory = ClientFactory()
        factory.protocol = SPICEServerProtocol
        factory.server = self

        reactor.connectTCP(SPICE_HOST, SPICE_PORT, factory)

    def dataReceived(self, data):
        # 将客户端数据转发给SPICE服务器
        if self.spice_server:
            self.spice_server.transport.write(data)

    def forwardSPICEServerData(self, data):
        # 将SPICE服务器数据转发给客户端
        self.transport.write(data)


class SPICEServerProtocol(Protocol):
    def connectionMade(self):
        # 与SPICE服务器建立连接后，将其与代理服务器的连接关联起来
        self.factory.server.spice_server = self

    def dataReceived(self, data):
        # 将SPICE服务器数据转发给代理服务器
        self.factory.server.forwardSPICEServerData(data)


class SPICEProxyFactory(Factory):
    def buildProtocol(self, addr):
        return SPICEProxyProtocol()


# 启动代理服务器
reactor.listenTCP(PROXY_PORT, SPICEProxyFactory(), interface=PROXY_HOST)
print('SPICE代理服务器已启动，监听在代理服务器IP和端口')

# 启动Twisted事件循环
reactor.run()
