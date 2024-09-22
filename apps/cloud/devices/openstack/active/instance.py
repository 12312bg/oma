from .openstack_except import exception_pass, exception_handler


class InstanceActives:
    @exception_pass
    def get_one(self, opensdk, uuid):
        instance = opensdk.conn.compute.find_server(uuid)
        return instance

    @exception_pass
    def delete(self, opensdk, uuid):
        instance = opensdk.conn.compute.delete_server(server=uuid)
        return instance

    @exception_pass
    def openstack_list_instance(self, opensdk, **kwargs):
        instance = opensdk.conn.compute.servers(details=True, all_projects="all", **kwargs)
        return instance

    @exception_pass
    def instance_os_start(self, opensdk, **kwargs):
        server = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.start_server(server=server)
        return instance

    @exception_pass
    def instance_os_stop(self, opensdk, **kwargs):
        server = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.stop_server(server=server)
        return instance

    @exception_handler
    def instance_os_reboot(self, opensdk, **kwargs):
        server = kwargs.get('instance_uuid')
        reboot_type = kwargs.get('reboot_type')
        instance = opensdk.conn.compute.reboot_server(server=server, reboot_type=reboot_type)
        return instance

    @exception_handler
    def instance_resize(self, opensdk, **kwargs):
        """实例配置变更"""
        flavor_uuid = kwargs.get('flavor_uuid')
        instance_uuid = kwargs.get('instance_uuid')
        instance = opensdk.conn.compute.resize_server(instance_uuid, flavor_uuid)
        return instance

    @exception_pass
    def instance_rename(self, opensdk, **kwargs):
        """修改实例名称"""
        instance_uuid = kwargs.get('instance_uuid')
        name = kwargs.get('name')
        instance = opensdk.conn.compute.update_server(server=instance_uuid, name=name)
        return instance

    @exception_handler
    def instance_rebuild(self, opensdk, **kwargs):
        """修改实例名称"""
        instance_uuid = kwargs.get('instance_uuid')
        image_uuid = kwargs.get('image_uuid')
        instance = opensdk.conn.compute.rebuild_server(server=instance_uuid, image=image_uuid)
        return instance

    @exception_handler
    def project_quota_list(self, opensdk, **kwargs):
        """修改实例名称"""
        instance_uuid = kwargs.get('instance_uuid')
        image_uuid = kwargs.get('image_uuid')
        instance = opensdk.conn.compute.get_quota_set(server=instance_uuid, image=image_uuid)
        return instance

    @exception_handler
    def instance_vnc(self, opensdk, **kwargs):
        """实例console"""
        instance_uuid = kwargs.get('instance_uuid')
        console_type = kwargs.get('console_type', 'novnc')
        instance = opensdk.conn.compute.create_console(server=instance_uuid, console_type=console_type)
        return instance

    @exception_pass
    def instance_delete(self, opensdk, **kwargs):
        instance_uuid = kwargs.get('instance_uuid')
        opensdk.conn.compute.delete_server(server=instance_uuid)
        return ''

    @exception_pass
    def instance_snapshot_create(self, opensdk, instance_uuid, snapshot_name):
        return opensdk.conn.compute.create_server_image(server=instance_uuid, name=snapshot_name, wait=True)


class HostActives:
    @exception_pass
    def host_list(self, opensdk, **kwargs):
        instance = opensdk.conn.compute.hypervisors(details=True)
        return instance


host_active = HostActives()
instance_active = InstanceActives()
