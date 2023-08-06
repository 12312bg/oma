from . import exception_pass, exception_handler
from . import get_openstacksdk

opensdk = get_openstacksdk()


class InstanceActives:
    @exception_pass
    def instance_os_start(self, **kwargs):
        server = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.start_server(server=server)
        return instance

    @exception_pass
    def instance_os_stop(self, **kwargs):
        server = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.stop_server(server=server)
        return instance

    @exception_pass
    def instance_os_reboot(self, **kwargs):
        server = kwargs.get('instance_uuid')
        reboot_type = kwargs.get('reboot_type')
        instance = opensdk.conn.compute.reboot_server(server=server, reboot_type=reboot_type)
        return instance


InstanceActive = InstanceActives()
