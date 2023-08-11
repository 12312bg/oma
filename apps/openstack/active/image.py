from . import exception_pass, exception_handler
from . import get_openstacksdk

opensdk = get_openstacksdk()


class ImageActives:
    @exception_pass
    def upload_image_local(self, image, file):
        with open(file, 'rb') as image_data:
            image_data_raw = image_data.read()
            opensdk.conn.image.upload_image(image, image_data_raw)
            return image


image_actives = ImageActives()
