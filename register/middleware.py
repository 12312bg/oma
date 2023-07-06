#!/usr/bin/env python3
# _*_ coding: utf-8 _*_
# @desc : 请求响应拦截

from fastapi import FastAPI, Request, status
# from starlette.requests import Request
from fastapi import Response
from fastapi.responses import JSONResponse
from utils.loggers import logger
from core.config import settings


def register_middleware(app: FastAPI):
    """ 请求响应拦截"""

    @app.middleware("http")
    async def logger_request(request: Request, call_next):
        return await call_next(request)
