from . import exception_pass, exception_handler,exception_handler2


class NetworkActives:
    @exception_pass
    def openstack_list_net(self, opensdk, **kwargs):
        network = opensdk.conn.network.networks(details=True, all_projects=all, **kwargs)
        return network

    @exception_pass
    def find_net(self, opensdk, **kwargs):
        net_uuid = kwargs.get('net_uuid')
        net = opensdk.conn.network.find_network(net_uuid)
        return net

    @exception_handler
    def openstack_add_net(self, opensdk, **kwargs):
        network = opensdk.conn.network.create_network(**kwargs)
        return network

    @exception_handler
    def openstack_delete_net(self, opensdk, net_uuid):
        opensdk.conn.network.delete_network(net_uuid)

    @exception_pass
    def group_list(self, opensdk, **kwargs):
        instance = opensdk.conn.network.security_groups()

        return instance

    @exception_pass
    def group_add(self, opensdk, **kwargs):
        instance = opensdk.conn.network.create_security_group(**kwargs)
        return instance

    @exception_pass
    def group_delete(self, opensdk, **kwargs):
        group_id_name = kwargs.get('group_uuid')
        instance = opensdk.conn.network.delete_security_group(group_id_name)
        return instance

    @exception_pass
    def group_rule_add(self, opensdk, **kwargs):
        rule_data = {
            "security_group_id": kwargs.get('security_group_id'),
            "direction": kwargs.get('direction'),
            "ethertype": kwargs.get('ethertype'),
            "protocol": kwargs.get('protocol'),
            "port_range_min": kwargs.get('port_range_min'),
            "port_range_max": kwargs.get('port_range_max'),
            "remote_ip_prefix": kwargs.get('remote_ip_prefix'),
            "remote_group_id": kwargs.get('remote_group_id')
        }
        security_group_rule = opensdk.conn.network.create_security_group_rule(**rule_data)
        return security_group_rule

    @exception_handler2
    def openstack_create_security_group_rule(self, opensdk, request_data):
        rule_data = {
            "security_group_id": request_data.security_group_id,
            "direction": request_data.direction,
            "ethertype": request_data.ethertype,
            "protocol": request_data.protocol,
            "port_range_min": request_data.port_range_min,
            "port_range_max": request_data.port_range_max,
            "remote_ip_prefix": request_data.remote_ip_prefix,
            "remote_group_id": request_data.remote_group_id
        }
        security_group_rule = opensdk.conn.network.create_security_group_rule(**rule_data)
        return security_group_rule

    @exception_pass
    def group_rule_list(self, opensdk, **kwargs):
        security_group_rule = opensdk.conn.network.security_group_rules(**kwargs)
        return security_group_rule

    @exception_pass
    def group_rule_delete(self, opensdk, rule_id):
        security_group_rule = opensdk.conn.network.delete_security_group_rule(rule_id)
        return security_group_rule

    @exception_handler
    def openstack_delete_security_group_rule(self, opensdk, uuid):
        security_group_rule = opensdk.conn.delete_security_group_rule(uuid)
        return security_group_rule


class SubNetworkAction:
    @exception_pass
    def openstack_list_subnet(self, opensdk, **kwargs):
        subnetwork = opensdk.conn.network.subnets(details=True, all_projects=all, **kwargs)
        return subnetwork

    @exception_handler
    def openstack_delete_subnet(self, opensdk, net_uuid):
        opensdk.conn.network.delete_subnet(net_uuid)

    @exception_handler
    def openstack_update_subnet(self, opensdk, uuid):
        sub_net = opensdk.conn.network.update_subnet(uuid)
        return sub_net

    @exception_handler
    def add_subnet(self, opensdk, **keyword):
        sub_net = opensdk.conn.network.create_subnet(**keyword)
        return sub_net


class NetportAction:
    @exception_pass
    def openstack_list_netports(self, opensdk, **kwargs):
        subnetwork = opensdk.conn.network.ports(details=True, all_projects=all, **kwargs)
        return subnetwork

    @exception_handler
    def openstack_add_netport(self, opensdk, **kwargs):
        netport = opensdk.conn.network.create_port(**kwargs)
        return netport

    @exception_handler
    def openstack_netport_list(self, opensdk, port_uuid):
        """实例网络端口卸载"""
        port = opensdk.conn.network.get_port(port_uuid)
        return port

    @exception_handler
    def openstack_netport_get(self, opensdk, port_uuid):
        """"""
        port = opensdk.conn.network.get_port(port_uuid)
        return port

    @exception_handler
    def openstack_delete_netport(self, opensdk, uuid):
        netport = opensdk.conn.network.delete_port(uuid)
        return netport

    @exception_handler
    def openstack_update_netport(self, opensdk, uuid):
        netport = opensdk.conn.network.update_port(uuid)
        return netport

    @exception_handler
    def openstack_interface_attach(self, opensdk, **kwargs):
        """实例网络端口挂载"""
        instance_id = kwargs.get('instance_id')
        port_id = kwargs.get('port_id')
        ret = opensdk.interfaceattach(instance_id, port_id)
        return ret

    @exception_handler
    def openstack_netport_list(self, opensdk, port_uuid):
        """实例网络端口卸载"""
        port = opensdk.conn.network.get_port(port_uuid)
        return port


network_active = NetworkActives()
sub_network_active = SubNetworkAction()
netport_active = NetportAction()
