from pydantic import BaseModel
from typing import Optional, List, Any


class Base:
    def to_dict(self):
        ret = {}
        for attr in self.__annotations__:
            ret[attr] = getattr(self, attr)
        return ret


class OpenstackAuth(BaseModel, Base):
    username: str
    password: str
    user_domain_name: Optional[str] = "Default"
    project_name: Optional[str] = "admin"
    project_domain_name: Optional[str] = 'Default'
    auth_url: str


class InstanceCreate(BaseModel, Base):
    name: Optional[str]
    image_uuid: Optional[str]
    networks: Optional[str]
    flavor_uuid: Optional[str]
    user_data: Optional[str]
    metadata: Optional[dict]
    block_device_mapping_v2: Optional[dict]
