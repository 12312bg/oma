from fastapi import APIRouter, Depends
from .views import test_router
test_routers = APIRouter()
test_routers.include_router(test_router)