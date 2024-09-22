from fastapi.encoders import jsonable_encoder
from utils.tools import run_in_background
from apps.cloud.cruds.instance import network_db, subnet_db
from ..openstakapis import get_openstacksdk
from ..active.network import network_active, sub_network_active
from .active_wait import wait_network_port_status


class OpenstackNetwork:
    @staticmethod
    def create(cloud, request_data, user, db):
        opensdk = get_openstacksdk(cloud)
        net_data = {
            'name': request_data.name,
            'admin_state_up': True,
            'provider_network_type': request_data.provider_network_type,
            'provider_physical_network': request_data.provider_physical_network,
            'provider_segmentation_id': request_data.provider_segmentation_id,
            'shared': request_data.is_shared}
        if request_data.provider_network_type == 'flat':
            del net_data['provider_segmentation_id']
        network = network_active.openstack_add_net(opensdk=opensdk, **net_data)
        request_data.net_uuid = network.id
        request_data.user_id = user.id
        _net = network_db.create_one(db=db, obj_in=request_data)

        if request_data.is_subnet and request_data.subnet_name and request_data.subnet_ipversion and request_data.subnet_mask:
            dhcp_pool = []
            if not request_data.subnet_gateway:
                request_data.subnet_gateway = None
            if request_data.subnet_pools:
                dhcp_sql = request_data.subnet_pools.replace('\n', '\\n')
                for i in request_data.subnet_pools.split('\n'):
                    dhcp_pool.append({'start': i.split(',')[0], 'end': i.split(',')[1]})
            else:
                dhcp_sql = None
            if request_data.subnet_dns:
                subnet_dns = request_data.subnet_dns.split('\n')
                dns_sql = request_data.subnet_dns.replace('\n', '\\n')
            else:
                subnet_dns = None
                dns_sql = None
            if request_data.subnet_is_pools:
                subbet_data = {
                    'network_id': network.id,
                    'name': request_data.subnet_name,
                    'cidr': request_data.subnet_mask,
                    'ip_version': request_data.subnet_ipversion[-1],
                    'gateway_ip': request_data.subnet_gateway,
                    'enable_dhcp': request_data.subnet_is_pools,
                    'dns_nameservers': subnet_dns,
                    'allocation_pools': dhcp_pool
                }
            else:
                subbet_data = {
                    'network_id': network.id,
                    'name': request_data.subnet_name,
                    'cidr': request_data.subnet_mask,
                    'ip_version': request_data.subnet_ipversion[-1],
                    'gateway_ip': request_data.subnet_gateway,
                    'enable_dhcp': request_data.subnet_is_pools
                }
            subnet = sub_network_active.add_subnet(opensdk, **subbet_data)
            run_in_background(wait_network_port_status, args=(opensdk, subnet, db, subnet, user.id, "ACTIVE", 'add_subnet'))
            subnet_data = {
                'name': request_data.subnet_name, 'dns_nameservers': dns_sql, 'network_id': network.id,
                'gateway_ip': request_data.subnet_gateway, 'ip_version': request_data.subnet_ipversion,
                'allocation_pools': dhcp_sql, 'cidr': request_data.subnet_mask,
                'is_dhcp_enabled': request_data.subnet_is_pools, 'is_gateway_enabled': request_data.subnet_is_gateway,
                'net_id': _net.id, 'user_id': request_data.user_id, 'subnet_uuid': subnet.id, 'create_time': request_data.create_time,
                'status': request_data.status}
            _subnet = subnet_db.create_one(db=db, obj_in=subnet_data)
        opensdk.close()

    @staticmethod
    def delete(auth, query):
        pass


class OpenstackSubnet:
    @staticmethod
    def create(auth, query):
        pass

    @staticmethod
    def delete(auth, query):
        pass


class OpenstackNetport:
    @staticmethod
    def create(auth, query):
        pass

    @staticmethod
    def delete(auth, query):
        pass


openstack_network = OpenstackNetwork()
openstack_subnet = OpenstackSubnet()
openstack_netport = OpenstackNetport()
