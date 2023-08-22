from . import exception_pass, exception_handler
from . import get_openstacksdk


class FlavorActives:

    @exception_pass
    def openstack_list_flavor(self, **kwargs):
        opensdk = get_openstacksdk()
        flavor = opensdk.conn.compute.flavors(details=True, all_projects=all, **kwargs)
        return flavor

    @exception_pass
    def flavor_find(self, **kwargs):
        opensdk = get_openstacksdk()
        flavor_uuid = kwargs.get('flavor_uuid')
        instance = opensdk.conn.compute.find_flavor(flavor_uuid)
        return instance

    @exception_handler
    def openstack_add_flavor(self, **kwargs):
        opensdk = get_openstacksdk()
        flavor = opensdk.conn.create_flavor(**kwargs)
        return flavor

    @exception_handler
    def openstack_delete_flavor(self, uuid):
        opensdk = get_openstacksdk()
        flavor = opensdk.conn.delete_flavor(uuid)
        return flavor


flavor_actives = FlavorActives()
