from .openstack_except import exception_pass, exception_handler


class SnapshotActive:
    @exception_pass
    def find_snapshot(self, opensdk, snapshot_uuid):
        volume = opensdk.conn.volume.find_snapshot(snapshot_uuid, all_projects=True)
        return volume

    @exception_pass
    def get_list(self, opensdk, **kwargs):
        return opensdk.conn.volume.snapshots(all_projects=True, **kwargs)

    @exception_pass
    def snapshot_delete(self, opensdk, snapshot_uuid):
        return opensdk.conn.volume.delete_snapshot(snapshot_uuid)


snapshot_active = SnapshotActive()
