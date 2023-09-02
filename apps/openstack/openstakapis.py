import openstack
import sys, json
import requests
import traceback
from apps.openstack.crud import cluster_db
from utils.loggers import logger
from openstack import connection

openstack.enable_logging(debug=False, path='openstack.log', stream=sys.stdout)


class OpenstackApis(object):
    def __init__(self, auth_url, project_name, username, password, user_domain_name="Default", project_domain_name="Default"):
        self.auth_url = auth_url
        self.project_name = project_name
        self.username = username
        self.password = password
        self.user_domain_name = user_domain_name
        self.project_domain_name = project_domain_name
        self.conn = self.create_connt()
        self.headers = {'X-Auth-Token': self.conn.auth_token, 'Content-Type': 'application/json; charset=UTF-8',
                        'Accept': '*/*'}

    def create_connt(self):
        conn = connection.Connection(
            auth_url=self.auth_url,
            project_name=self.project_name,
            username=self.username,
            password=self.password,
            user_domain_name=self.user_domain_name,
            project_domain_name=self.project_domain_name
            # identity_cache_seconds=30000,
            # timeit=1,
            # identity_provider_recheck_frequencies=100
        )
        return conn

    def close(self):
        self.conn.close()

    def create_image(self, **query):
        new_image = self.conn.image.create_image(**query)
        return new_image

    def create_flavor(self, **query):
        flavor = self.conn.create_flavor(**query)

    def create_net(self):
        network = self.conn.network.create_network(name='my_network')

    def create_instance(self, **query):
        vm = self.conn.compute.create_server(**query)
        return vm

    def get_instance(self, **query):
        print(self.conn.auth_token)
        # for i in self.conn.compute.servers(details=True, all_projects=True, **query):
        #     # print(i.to_dict())

    def cinder_activate(self, params, uuid):
        cinder_service = self.conn.block_store
        cinder_endpoint = cinder_service.get_endpoint()
        ret = requests.post(url=cinder_endpoint + f'/volumes/{uuid}/action', headers=self.headers, data=json.dumps(params), timeout=3)
        return ret

    def console_url(self, params, uuid):
        computer_endpoint = self.conn.compute.get_endpoint()
        ret = requests.post(url=computer_endpoint + f'/servers/{uuid}/action', headers=self.headers, data=json.dumps(params), timeout=3)
        return ret

    def interfaceattach(self, server_id, port_id):
        data = {
            "interfaceAttachment": {
                "port_id": port_id
            }
        }
        nova_endpoint = self.conn.compute.get_endpoint()
        url = f"{nova_endpoint}/servers/{server_id}/os-interface"
        ret = requests.post(url=url, headers=self.headers, data=json.dumps(data), timeout=60)
        return ret

    def interfacedetach(self, server_id, port_id):
        nova_endpoint = self.conn.compute.get_endpoint()
        url = f"{nova_endpoint}/servers/{server_id}/os-interface/{port_id}"
        ret = requests.delete(url=url, headers=self.headers, timeout=60)
        return ret

    def renameflavor(self, flavor_uuid, name):
        data = {'flavor': {'description': name}}
        nova_endpoint = self.conn.compute.get_endpoint()
        url = f"{nova_endpoint}/flavors/{flavor_uuid}"
        ret = requests.put(url=url, headers=self.headers, json=data)
        return ret

    def get_volume(self, uuid):
        pass


def get_openstacksdk(db, cloud=None):
    try:
        if cloud:
            cloud_obj = cloud
        else:
            cloud_obj = cluster_db.get_filter(db=db, filters={})
        print(cloud_obj.id)
        username = cloud_obj.username
        password = cloud_obj.password
        user_domain_name = 'Default'
        project_name = 'admin'
        project_domain_name = 'Default'
        auth_url = cloud_obj.url
        opensdk = OpenstackApis(auth_url, project_name, username, password, user_domain_name, project_domain_name)
        return opensdk
    except Exception as e:
        logger.error(f'OpenStack异常,检查openstack集群{e}---{str(traceback.print_exc())}')
        traceback.print_exc()
        return None
