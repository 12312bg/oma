from . import exception_pass, exception_handler
from . import get_openstacksdk




class ImageActives:
    @exception_pass
    def openstack_list_image(self, **kwargs):
        opensdk = get_openstacksdk()
        images = opensdk.conn.image.images(details=True, all_projects=all, **kwargs)
        return images

    @exception_handler
    def create_image_local(self, **kwargs):
        opensdk = get_openstacksdk()
        image = opensdk.conn.image.create_image(**kwargs)
        return image

    @exception_handler
    def openstack_import_image(self, image, method, uri):
        opensdk = get_openstacksdk()
        image = opensdk.conn.image.import_image(image, method=method, uri=uri)
        return image

    @exception_handler
    def openstack_update_image(self, image_id, **kwargs):
        opensdk = get_openstacksdk()
        image = opensdk.conn.image.update_image(image=image_id, **kwargs)
        return image


image_actives = ImageActives()
