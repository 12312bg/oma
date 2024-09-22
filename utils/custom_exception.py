# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/2/21 13:45
@Function: 
@version :  1.0
@Desc    :  None
"""
from fastapi import HTTPException
from openstack import exceptions
from utils.exception import ExceptionStatus
from utils.loggers import logger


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


def exception_handler(func):
    def wrapper(*args, **kwargs):
        is_except = True
        if not kwargs.get('is_except') is None:
            is_except = kwargs.pop('is_except')
        try:
            return func(*args, **kwargs)
        except exceptions.ResourceNotFound as e:
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail="资源不存在")
            return e
        except exceptions.BadRequestException as e:
            logger.error(e)
            if is_except:
                excep_code(e)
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
            return e
        except Exception as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])
            return e

    return wrapper


def exception_handler2(func):
    def wrapper(*args, **kwargs):
        is_except = True
        if not kwargs.get('is_except') is None:
            is_except = kwargs.pop('is_except')
        try:
            return func(*args, **kwargs), 1
        except exceptions.ResourceNotFound as e:
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4104_EXCE['code'], detail="资源不存在")
            return e, 0
        except exceptions.BadRequestException as e:
            logger.error(e)
            if is_except:
                excep_code(e)
            return e, 0
        except exceptions.ConflictException as e:
            logger.error(e)
            if is_except:
                excep_code(e)
            return e, 0
        except exceptions.SDKException as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4111_EXCE['code'], detail=ExceptionStatus.CODE_4111_EXCE['msg'])
            return e, 0
        except Exception as e:
            logger.error(e)
            if is_except:
                raise HTTPException(status_code=ExceptionStatus.CODE_4110_EXCE['code'], detail=ExceptionStatus.CODE_4110_EXCE['msg'])
            return e, 0

    return wrapper


def exception_pass(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except exceptions.ResourceNotFound as e:
            logger.error(e)
            return e
        except exceptions.BadRequestException as e:
            logger.error(e)
            return e
        except exceptions.ConflictException as e:
            logger.error(e)
            return e
        except exceptions.SDKException as e:
            logger.error(e)
            return e
        except Exception as e:
            logger.error(e)
            return e
    return wrapper
