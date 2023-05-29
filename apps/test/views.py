from fastapi import APIRouter, Depends
from libs.response import respon_200, respon_2000

test_router = APIRouter(tags=['test'])


@test_router.post("/test/info", summary="test")
def server_info():
    data = {}
    return respon_2000(data=data)
