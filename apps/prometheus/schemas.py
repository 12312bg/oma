import time
from typing import Optional, Any
from pydantic import BaseModel, Field, Required


class PageList(BaseModel):
    page: Optional[int] = 1
    size: Optional[int] = 10


class DataInfo(BaseModel):
    id: Optional[int] = None
    ip: Optional[str] = None
    job: Optional[str] = None
    type: Optional[str] = None
    instance_uuid: Optional[str] = None
