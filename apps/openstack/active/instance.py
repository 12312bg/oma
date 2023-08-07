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

    @exception_pass
    def instance_resize(self, **kwargs):
        """实例配置变更"""
        flavor_uuid = kwargs.get('flavor_uuid')
        instance_uuid = kwargs.get('instance_uuid')
        # flavor = opensdk.conn.compute.find_flavor(flavor_uuid)
        # instance = opensdk.conn.compute.get_server(instance_uuid)
        instance = opensdk.conn.compute.resize_server(instance_uuid, flavor_uuid)
        return instance

    @exception_pass
    def instance_rename(self, **kwargs):
        """修改实例名称"""
        instance_uuid = kwargs.get('instance_uuid')
        name = kwargs.get('name')
        instance = opensdk.conn.compute.update_server(server=instance_uuid, name=name)
        return instance


InstanceActive = InstanceActives()
