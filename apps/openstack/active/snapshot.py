from . import exception_pass, exception_handler


class SnapshotActive:
    @exception_pass
    def find_snapshot(self, opensdk, snapshot_uuid):
        volume = opensdk.conn.volume.find_snapshot(name_or_id=snapshot_uuid, all_projects=True)
        return volume

    @exception_pass
    def get_list(self, opensdk):
        return opensdk.conn.volume.snapshots(all_projects=True)


snapshot_active = SnapshotActive()
