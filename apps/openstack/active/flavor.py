from . import exception_pass, exception_handler
from . import get_openstacksdk

opensdk = get_openstacksdk()


class FlavorActives:
    @exception_pass
    def flavor_find(self, **kwargs):
        flavor_uuid = kwargs.get('flavor_uuid')
        instance = opensdk.conn.compute.find_flavor(flavor_uuid)
        return instance


flavor_actives = FlavorActives()
