from . import exception_pass, exception_handler
from . import get_openstacksdk

opensdk = get_openstacksdk()


class NetworkActives:
    @exception_pass
    def find_net(self, **kwargs):
        net_uuid = kwargs.get('net_uuid')
        net = opensdk.conn.network.find_network(net_uuid)
        return net

    @exception_handler
    def openstack_add_net(self, **kwargs):
        network = opensdk.conn.network.create_network(**kwargs)
        return network

    @exception_handler
    def openstack_delete_net(self, net_uuid):
        opensdk.conn.network.delete_network(net_uuid)

    @exception_pass
    def group_list(self, **kwargs):
        instance = opensdk.conn.network.security_groups()
        return instance

    @exception_pass
    def group_add(self, **kwargs):
        instance = opensdk.conn.network.create_security_group(**kwargs)
        return instance

    @exception_pass
    def group_delete(self, **kwargs):
        group_id_name = kwargs.get('group_uuid')
        instance = opensdk.conn.network.delete_security_group(group_id_name)
        return instance

    @exception_pass
    def group_rule_add(self, **kwargs):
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

    @exception_pass
    def group_rule_list(self, **kwargs):
        security_group_rule = opensdk.conn.network.security_group_rules(**kwargs)
        return security_group_rule

    @exception_pass
    def group_rule_delete(self, rule_id):
        security_group_rule = opensdk.conn.network.delete_security_group_rule(rule_id)
        return security_group_rule


class SubNetworkAction:
    @exception_handler
    def openstack_delete_subnet(self, net_uuid):
        opensdk.conn.network.delete_subnet(net_uuid)

    @exception_handler
    def openstack_update_subnet(self, uuid):
        sub_net = opensdk.conn.network.update_subnet(uuid)
        return sub_net


class NetportAction:
    @exception_handler
    def openstack_add_netport(self, **kwargs):
        netport = opensdk.conn.network.create_port(**kwargs)
        return netport


network_active = NetworkActives()
sub_network_active = SubNetworkAction()
netport_active = NetportAction()
