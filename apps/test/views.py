from fastapi import APIRouter, Depends
from utils.response import respon_200, respon_2000

test_router = APIRouter(tags=['test'])


@test_router.post("/test/info", summary="test")
async def server_info():
    data = {}
    return respon_2000(data=data)
