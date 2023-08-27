from . import exception_pass, exception_handler
from . import get_openstacksdk




class InstanceActives:
    @exception_pass
    def get_one(self, uuid):
        opensdk = get_openstacksdk()
        instance = opensdk.conn.compute.find_server(uuid)
        return instance
    # @exception_pass
    def openstack_list_instance(self, **kwargs):
        opensdk = get_openstacksdk()
        instance = opensdk.conn.compute.servers(details=True, **kwargs)
        return instance

    @exception_pass
    def instance_os_start(self, **kwargs):
        server = kwargs.get('instance_uuid')
        opensdk = get_openstacksdk()
        instance = opensdk.conn.compute.start_server(server=server)
        return instance

    @exception_pass
    def instance_os_stop(self, **kwargs):
        opensdk = get_openstacksdk()
        server = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.stop_server(server=server)
        return instance

    @exception_handler
    def instance_os_reboot(self, **kwargs):
        opensdk = get_openstacksdk()
        server = kwargs.get('instance_uuid')
        reboot_type = kwargs.get('reboot_type')
        instance = opensdk.conn.compute.reboot_server(server=server, reboot_type=reboot_type)
        return instance

    @exception_handler
    def instance_resize(self, **kwargs):
        """实例配置变更"""
        opensdk = get_openstacksdk()
        flavor_uuid = kwargs.get('flavor_uuid')
        instance_uuid = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.resize_server(instance_uuid, flavor_uuid)
        return instance

    @exception_pass
    def instance_rename(self, **kwargs):
        """修改实例名称"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('instance_uuid')
        name = kwargs.get('name')
        instance = opensdk.conn.compute.update_server(server=instance_uuid, name=name)
        return instance

    @exception_handler
    def instance_rebuild(self, **kwargs):
        """修改实例名称"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('instance_uuid')
        image_uuid = kwargs.get('image_uuid')
        instance = opensdk.conn.compute.rebuild_server(server=instance_uuid, image=image_uuid)
        return instance

    @exception_handler
    def project_quota_list(self, **kwargs):
        """修改实例名称"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('instance_uuid')
        image_uuid = kwargs.get('image_uuid')
        instance = opensdk.conn.compute.get_quota_set(server=instance_uuid, image=image_uuid)
        return instance

    @exception_handler
    def instance_vnc(self, **kwargs):
        """实例console"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('instance_uuid')
        console_type = kwargs.get('console_type', 'novnc')
        instance = opensdk.conn.compute.create_console(server=instance_uuid, console_type=console_type)
        return instance


class HostActives:
    @exception_pass
    def host_list(self, **kwargs):
        opensdk = get_openstacksdk()
        instance = opensdk.conn.compute.hypervisors(details=True)
        return instance


host_active = HostActives()
instance_active = InstanceActives()
