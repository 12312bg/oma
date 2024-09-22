from .schemas import InstanceCreate, OpenstackAuth
from ..openstakapis import get_openstacksdk


def create(auth, query):
    # 校验
    v_data = InstanceCreate(**query)
    v_auth = OpenstackAuth(**auth)
    opensdk = get_openstacksdk(cloud=v_auth)
    instance = opensdk.create_instance(**v_data.to_dict())
