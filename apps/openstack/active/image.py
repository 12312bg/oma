from . import exception_pass, exception_handler


class ImageActives:
    @exception_pass
    def openstack_list_image(self, opensdk, **kwargs):
        images = opensdk.conn.image.images(details=True, all_projects=all, **kwargs)
        return images

    @exception_handler
    def create_image_local(self, opensdk, **kwargs):
        image = opensdk.conn.image.create_image(**kwargs)
        return image

    @exception_handler
    def openstack_import_image(self, opensdk, image, method, uri):
        image = opensdk.conn.image.import_image(image, method=method, uri=uri)
        return image

    @exception_handler
    def openstack_update_image(self, opensdk, image_id, **kwargs):
        image = opensdk.conn.image.update_image(image=image_id, **kwargs)
        return image

    @exception_handler
    def delete(self,opensdk,image_uuid):
        opensdk.conn.image.delete_image(image_uuid)
image_actives = ImageActives()
