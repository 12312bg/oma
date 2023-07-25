from fastapi import HTTPException
from openstack import exceptions
from .openstakapis import OpenstackApis, get_openstacksdk
from utils.exception import ExceptionStatus
from utils.loggers import logger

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
        try:
            return func(*args, **kwargs)
        except exceptions.BadRequestException as e:
            logger.error(e)
            print('BadRequestException')
            excep_code(e)
        except exceptions.ConflictException as e:
            logger.error(e)
            print('ConflictException')
            excep_code(e)
        except exceptions.SDKException as e:
            logger.error(e)
            print('SDKException')
            raise HTTPException(status_code=ExceptionStatus.CODE_4111_EXCE['code'], detail=ExceptionStatus.CODE_4111_EXCE['msg'])
        except Exception as e:
            print('Exception')
            logger.error(e)
            raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])

    return wrapper


class OpenstackActive:
    @staticmethod
    @exception_handler_decorator
    def openstack_delete_net(net_uuid):
        opensdk.conn.network.delete_network(net_uuid)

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
    def openstack_create_security_group_rule(**kwargs):
        security_group_rule = opensdk.conn.create_security_group_rule(**kwargs)
        return security_group_rule

    @staticmethod
    @exception_handler_decorator
    def openstack_delete_security_group_rule(uuid):
        security_group_rule = opensdk.conn.delete_security_group_rule(uuid)
        return security_group_rule
