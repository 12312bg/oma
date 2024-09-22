from twisted.internet import reactor
from twisted.internet.protocol import Protocol, Factory
from twisted.protocols.basic import LineReceiver

# 定义目标网络地址转换表
DNAT_TABLE = {
    '172.24.1.42:9001': '172.24.1.150:5901',
    # 添加更多的外部IP和对应的内部IP映射
}


class SPICEDNATProtocol(LineReceiver):
    def connectionMade(self):
        # 当客户端连接时，打印连接信息
        print(f'客户端 {self.transport.getPeer()} 连接成功')

    def lineReceived(self, line):
        # 获取客户端发送的数据包
        packet = line.decode()

        # 解析数据包，提取源IP和目标IP
        source_ip, destination_ip, data = packet.split(' ')
        source_ip = source_ip.strip()
        destination_ip = destination_ip.strip()

        # 根据目标网络地址转换表映射外部IP到对应的内部IP
        if destination_ip in DNAT_TABLE:
            destination_ip = DNAT_TABLE[destination_ip]

        # 构建转发的数据包
        forwarded_packet = f'{source_ip} {destination_ip} {data}'.encode()

        # 打印转发的数据包信息
        print(f'转发数据包: {forwarded_packet}')

        # 转发数据包给目标地址
        self.factory.forwardPacket(forwarded_packet)


class SPICEDNATFactory(Factory):
    def __init__(self):
        self.clients = []

    def buildProtocol(self, addr):
        protocol = SPICEDNATProtocol()
        protocol.factory = self
        self.clients.append(protocol)
        return protocol

    def forwardPacket(self, packet):
        # 转发数据包给所有客户端
        for client in self.clients:
            client.sendLine(packet)


# 启动SPICE DNAT服务
reactor.listenTCP(9000, SPICEDNATFactory())
print('SPICE DNAT服务已启动，监听在端口9000')

# 启动Twisted事件循环
reactor.run()
