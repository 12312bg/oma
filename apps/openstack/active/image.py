from . import exception_pass, exception_handler
from . import get_openstacksdk

opensdk = get_openstacksdk()


class ImageActives:
    @exception_handler
    def create_image_local(self, **kwargs):
        image = opensdk.conn.image.create_image(**kwargs)
        return image


image_actives = ImageActives()
