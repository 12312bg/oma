# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  crud.py
@time   :  2023/6/29  21:37
@version:  1.0
@Desc   :  None
"""
from typing import Any, Dict, Union, Optional, TypeVar
from sqlalchemy.orm import Session
from sqlalchemy import or_
import time
import os
from fastapi import HTTPException
from utils.exception import ExceptionStatus
import random

from db.base import CRUDBase
from .models import SysLogs, SysSeting, SysGlobal
from .schemas import SysLogsCreate, SysLogsUpdate, SysGlobalCreate, SysGlobalUpdate


class CRUDSysLogs(CRUDBase[SysLogs, SysLogsCreate, SysLogsUpdate]):
    pass


class CRUDGlobal(CRUDBase[SysGlobal, SysGlobalCreate, SysGlobalUpdate]):
    pass


syslog_db = CRUDSysLogs(SysLogs)
global_db = CRUDGlobal(SysGlobal)
