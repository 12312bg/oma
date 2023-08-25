from . import exception_pass, exception_handler
from apps.openstack.openstakapis import get_openstacksdk
from apps.openstack.rsync.volume_sync import volume_sync


class VolumeActive:
    def get_one(self, volume_uuid):
        opensdk = get_openstacksdk()
        volume = opensdk.conn.volume.find_volume(volume_uuid, all_projects=True)
        return volume

    @exception_pass
    def openstack_create_volume(self, **kwargs):
        """block_storage/create"""
        opensdk = get_openstacksdk()
        _volume = opensdk.conn.block_storage.create_volume(**kwargs)
        img = opensdk.conn.block_storage.wait_for_status(_volume, status='available')
        volume_sync(_volume)
        return _volume

    @exception_pass
    def openstack_attachment_volume(self, **kwargs):
        """block_storage/create"""
        opensdk = get_openstacksdk()
        server = kwargs.get("server")
        volume = kwargs.get('volume')
        opensdk.conn.compute.create_volume_attachment(**kwargs)
        _volume = opensdk.conn.block_store.volumes(id=volume, details=True)
        for i in _volume:
            img = opensdk.conn.block_storage.wait_for_status(i, status='in-use')
            volume_sync(img)
        return _volume

    @exception_pass
    def openstack_list_volume(self, **kwargs):
        opensdk = get_openstacksdk()
        volumes = opensdk.conn.block_store.volumes(details=True, all_projects=all, **kwargs)
        return volumes

    @exception_handler
    def renma(self, **kwargs):
        opensdk = get_openstacksdk()
        volume_uuid = kwargs.get('volume_uuid')
        name = kwargs.get('name')
        volume = opensdk.conn.volume.update_volume(volume_uuid, name=name)
        return volume

    @exception_handler
    def add(self, **kwargs):
        opensdk = get_openstacksdk()
        volume = opensdk.conn.block_storage.create_volume(**kwargs)
        return volume

    @exception_handler
    def create_attachment(self, **kwargs):
        """卷挂载"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('instance_uuid')
        volume_uuid = kwargs.get('volume_uuid')
        volume = opensdk.conn.compute.create_volume_attachment(instance_uuid, volume_uuid)
        return volume

    @exception_handler
    def delete_attachment(self, **kwargs):
        """分离"""
        opensdk = get_openstacksdk()
        instance_uuid = kwargs.get('volume')
        volume_uuid = kwargs.get('server')
        volume = opensdk.conn.compute.delete_volume_attachment(instance_uuid, volume_uuid)
        return volume

    @exception_handler
    def resize(self, **kwargs):
        """扩容"""
        opensdk = get_openstacksdk()
        size = kwargs.get('size')
        volume_uuid = kwargs.get('volume_uuid')
        params = {"os-extend": {"new_size": size}}
        ret = opensdk.cinder_activate(params=params, uuid=volume_uuid)
        volume = self.get_one(volume_uuid)
        return volume

    @exception_handler
    def create_snapshot(self, **kwargs):
        """分离"""
        opensdk = get_openstacksdk()
        snapshot_name = kwargs.get('snapshot_name')
        volume_uuid = kwargs.get('volume_uuid')
        volume = opensdk.conn.block_store.create_snapshot(volume_id=volume_uuid, name=snapshot_name)
        return volume

    @exception_handler
    def delete(self, uuid):
        opensdk = get_openstacksdk()
        _v = self.get_one(uuid)
        if not _v is None:
            if _v.status != 'deleting':
                _volume = opensdk.conn.volume.delete_volume(uuid)
                return _volume
        else:
            return False


volume_actives = VolumeActive()
