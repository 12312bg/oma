from fastapi import HTTPException
from openstack import exceptions
from .openstakapis import OpenstackApis, get_openstacksdk
from utils.exception import ExceptionStatus
from utils.loggers import logger
from .openstack_sync import OpenstackRsync
from fastapi import BackgroundTasks
from .crud import volume_db

opensdk = get_openstacksdk()


def excep_code(e):
    if e.status_code == 409:
        raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail=e.details)
    elif e.status_code == 400:
        raise HTTPException(status_code=ExceptionStatus.CODE_4100_EXCE['code'], detail=ExceptionStatus.CODE_4100_EXCE['msg'])
    elif e.status_code == 401:
        raise HTTPException(status_code=ExceptionStatus.CODE_4105_EXCE['code'], detail=ExceptionStatus.CODE_4105_EXCE['msg'])
    elif e.status_code == 403:
        raise HTTPException(status_code=ExceptionStatus.CODE_4107_EXCE['code'], detail=ExceptionStatus.CODE_4107_EXCE['msg'])
    elif e.status_code == 404:
        raise HTTPException(status_code=ExceptionStatus.CODE_4106_EXCE['code'], detail=ExceptionStatus.CODE_4106_EXCE['msg'])
    elif e.status_code == 413:
        raise HTTPException(status_code=ExceptionStatus.CODE_4108_EXCE['code'], detail=ExceptionStatus.CODE_4108_EXCE['msg'])
    elif e.status_code == 500:
        raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])
    else:
        raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])


def exception_handler_decorator(func):
    def wrapper(*args, **kwargs):

        is_except = True
        if not kwargs.get('is_except') is None:
            is_except = kwargs.pop('is_except')
        try:
            return func(*args, **kwargs)
        except exceptions.ResourceNotFound:
            raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail="资源不存在")
        except exceptions.BadRequestException as e:
            logger.error(e)
            if is_except:
                excep_code(e)
            else:
                return e
        except exceptions.ConflictException as e:
            logger.error(e)
            if is_except:
                excep_code(e)
            return e
        except exceptions.SDKException as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4111_EXCE['code'], detail=ExceptionStatus.CODE_4111_EXCE['msg'])
            else:
                return e
        except Exception as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])
            else:
                return e

    return wrapper


class OpenstackActive:
    @staticmethod
    @exception_handler_decorator
    def openstack_interface_attach(**kwargs):
        """实例网络端口挂载"""
        instance_id = kwargs.get('instance_id')
        port_id = kwargs.get('port_id')
        ret = opensdk.interfaceattach(instance_id, port_id)
        return ret

    @staticmethod
    @exception_handler_decorator
    def openstack_interface_detach(**kwargs):
        """实例网络端口卸载"""
        instance_id = kwargs.get('instance_id')
        port_id = kwargs.get('port_id')
        ret = opensdk.interfacedetach(instance_id, port_id)
        return ret

    @staticmethod
    @exception_handler_decorator
    def openstack_netport_list(port_uuid):
        """实例网络端口卸载"""
        port = opensdk.conn.network.get_port(port_uuid)
        return port

    @staticmethod
    @exception_handler_decorator
    def openstack_create_port_ip(port_id, subnet_id, ip_address):
        """实例网络端口ip白名单"""
        opensdk.conn.conn.network.create_port_ip(
            port_id=port_id,
            subnet_id=subnet_id,
            ip_address=ip_address
        )

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_net(net_uuid):
        opensdk.conn.network.delete_network(net_uuid)

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_subnet(net_uuid):
        opensdk.conn.network.delete_subnet(net_uuid)

    @staticmethod
    @exception_handler_decorator
    def openstack_update_subnet(uuid):
        sub_net = opensdk.conn.network.update_subnet(uuid)
        return sub_net

    @staticmethod
    @exception_handler_decorator
    def openstack_add_net(**kwargs):
        network = opensdk.conn.network.create_network(**kwargs)
        return network

    @staticmethod
    @exception_handler_decorator
    def openstack_add_subnet(**kwargs):
        subnetwork = opensdk.conn.network.create_subnet(**kwargs)
        return subnetwork

    @staticmethod
    @exception_handler_decorator
    def openstack_add_netport(**kwargs):
        netport = opensdk.conn.network.create_port(**kwargs)
        return netport

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_netport(uuid):
        netport = opensdk.conn.network.delete_port(uuid)
        return netport

    @staticmethod
    @exception_handler_decorator
    def openstack_update_netport(uuid):
        netport = opensdk.conn.network.update_port(uuid)
        return netport

    @staticmethod
    @exception_handler_decorator
    def openstack_add_flavor(**kwargs):
        flavor = opensdk.conn.create_flavor(**kwargs)
        return flavor

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_flavor(uuid):
        flavor = opensdk.conn.delete_flavor(uuid)
        return flavor

    @staticmethod
    @exception_handler_decorator
    def openstack_import_image(image, method, uri):
        image = opensdk.conn.image.import_image(image, method=method, uri=uri)
        return image

    @staticmethod
    @exception_handler_decorator
    def openstack_upload_image(image, file):
        image = opensdk.conn.image.upload(image, file)
        return image

    @staticmethod
    @exception_handler_decorator
    def openstack_update_image(image_id, **kwargs):
        image = opensdk.conn.image.update_image(image=image_id, **kwargs)
        return image

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_volume(uuid):
        """block_storage/"""
        _volume = opensdk.conn.block_storage.delete_volume(uuid)
        return _volume

    @staticmethod
    @exception_handler_decorator
    def openstack_create_volume(**kwargs):
        """block_storage/create"""
        _volume = opensdk.conn.block_storage.create_volume(**kwargs)
        img = opensdk.conn.block_storage.wait_for_status(_volume, status='available')
        OpenstackRsync.sync_vloume(volume=_volume)
        return _volume

    @staticmethod
    @exception_handler_decorator
    def openstack_attachment_volume(**kwargs):
        """block_storage/create"""
        server = kwargs.get("server")
        volume = kwargs.get('volume')
        opensdk.conn.compute.create_volume_attachment(**kwargs)
        _volume = opensdk.conn.block_store.volumes(id=volume, details=True)
        for i in _volume:
            img = opensdk.conn.block_storage.wait_for_status(i, status='in-use')
            OpenstackRsync.sync_vloume(volume=img)
        return _volume

    @staticmethod
    @exception_handler_decorator
    def openstack_create_security_group_rule(request_data):
        rule_data = {
            "security_group_id": request_data.security_group_id,
            "direction": request_data.direction,
            "ethertype": request_data.ethertype,
            "protocol": request_data.protocol,
            "port_range_min": request_data.port_range_min,
            "port_range_max": request_data.port_range_max,
            "remote_ip_prefix": request_data.remote_ip_prefix,
            "remote_group_id": request_data.remote_group_id
        }
        security_group_rule = opensdk.conn.network.create_security_group_rule(**rule_data)
        return security_group_rule

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_security_group_rule(uuid):
        security_group_rule = opensdk.conn.delete_security_group_rule(uuid)
        return security_group_rule

    @staticmethod
    @exception_handler_decorator
    def openstack_list_instance(**kwargs):
        instance = opensdk.conn.compute.servers(details=True, **kwargs)
        return instance

    @staticmethod
    @exception_handler_decorator
    def openstack_list_volume(**kwargs):
        volumes = opensdk.conn.block_store.volumes(details=True, all_projects=all, **kwargs)
        return volumes

    @staticmethod
    @exception_handler_decorator
    def openstack_list_net(**kwargs):
        network = opensdk.conn.network.networks(details=True, all_projects=all, **kwargs)
        return network

    @staticmethod
    @exception_handler_decorator
    def openstack_list_subnet(**kwargs):
        subnetwork = opensdk.conn.network.subnets(details=True, all_projects=all, **kwargs)
        return subnetwork

    @staticmethod
    @exception_handler_decorator
    def openstack_list_netports(**kwargs):
        subnetwork = opensdk.conn.network.ports(details=True, all_projects=all, **kwargs)
        return subnetwork

    @staticmethod
    @exception_handler_decorator
    def openstack_list_ports(**kwargs):
        ports = opensdk.conn.network.ports(details=True, all_projects=all, **kwargs)
        return ports

    @staticmethod
    @exception_handler_decorator
    def openstack_list_image(**kwargs):
        images = opensdk.conn.image.images(details=True, all_projects=all, **kwargs)
        return images

    @staticmethod
    @exception_handler_decorator
    def openstack_list_flavor(**kwargs):
        flavor = opensdk.conn.compute.flavors(details=True, all_projects=all, **kwargs)
        return flavor
