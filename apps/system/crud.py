# -*- coding: utf-8 -*-
"""
@author :  llq
@file   :  instance.py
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
from .models import SysLogs, SysSeting, SysGlobal, SysDictTheme, SysDictTitle, Project, Region
from .schemas import SysLogsCreate, SysLogsUpdate, SysGlobalCreate, SysGlobalUpdate, SysDictTitleCreate, SysDictThemeUpdate, SysDictThemeCreate, SysDictTitleUpdate, ProjectCreate, ProjectUpdate, RegionCreate, RegionUpdate


class CRUDSysLogs(CRUDBase[SysLogs, SysLogsCreate, SysLogsUpdate]):
    pass


class CRUDGlobal(CRUDBase[SysGlobal, SysGlobalCreate, SysGlobalUpdate]):
    pass


class CRUDSysDictTheme(CRUDBase[SysDictTheme, SysDictThemeCreate, SysDictThemeUpdate]):
    pass


class CRUDSysDictData(CRUDBase[SysDictTitle, SysDictTitleCreate, SysDictTitleUpdate]):
    pass


class CRUDSysProject(CRUDBase[Project, ProjectCreate, ProjectUpdate]):
    pass


class CRUDSysRegion(CRUDBase[Region, RegionCreate, RegionUpdate]):
    pass


syslog_db = CRUDSysLogs(SysLogs)
global_db = CRUDGlobal(SysGlobal)
dict_theme_db = CRUDSysDictTheme(SysDictTheme)
dict_title_db = CRUDSysDictData(SysDictTitle)
project_db = CRUDSysProject(Project)
region_db = CRUDSysRegion(Region)
