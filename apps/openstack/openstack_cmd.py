from openstack import exceptions
from .openstakapis import OpenstackApis, get_openstacksdk

opensdk = get_openstacksdk()


def exception_handler_decorator(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except exceptions.ResourceTimeout as e:
            return e
        except exceptions.BadRequestException as e:
            return e
        except exceptions.HttpException as e:
            return e
        except exceptions.SDKException as e:
            return e
        except Exception as e:
            return e

    return wrapper


@exception_handler_decorator
def delete_net(net_uuid):
    opensdk.conn.network.delete_network(net_uuid)
