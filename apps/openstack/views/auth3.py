import time

from fastapi import APIRouter, Depends, HTTPException, Request, Form, status
from pydantic import BaseModel
from passlib.context import CryptContext
from typing import Dict
# import jwt
from jose import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.responses import RedirectResponse
import base64
from cryptography.hazmat.backends import default_backend
from datetime import datetime, timedelta

auth_router = APIRouter(tags=['auth3'])
# 模拟数据库
clients_db: Dict[str, str] = {}
auth_codes_db: Dict[str, str] = {}

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
secret_key = "your-secret-key"


def create_pem():
    # 生产密钥对
    from cryptography.hazmat.backends import default_backend
    from cryptography.hazmat.primitives.asymmetric import rsa

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
        backend=default_backend()
    )

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    public_key = private_key.public_key()
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    # 将私钥保存到文件
    with open("private_key.pem", "wb") as private_file:
        private_file.write(private_pem)

    # 将公钥保存到文件
    with open("public_key.pem", "wb") as public_file:
        public_file.write(public_pem)


def int_to_bytes(n):
    return n.to_bytes((n.bit_length() + 7) // 8, "big")


def get_jwks():
    with open('public_key.pem', "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read(),
            backend=default_backend()
        )
    e = public_key.public_numbers().e
    n = public_key.public_numbers().n
    e_b64 = base64.urlsafe_b64encode(int_to_bytes(e)).decode("utf-8").rstrip("=")
    n_b64 = base64.urlsafe_b64encode(int_to_bytes(n)).decode("utf-8").rstrip("=")
    # 创建包含公钥信息的 JSON 对象
    public_key_json = {
        "keys": [
            {
                "kty": "RSA",
                "kid": "your_key_id",
                "e": e_b64,
                "n": n_b64,
                "alg": "RS256",
                "use": "sig"
            }
        ]
    }
    return public_key_json


def create_access_token(payload: dict) -> str:
    with open('private_key.pem', "rb") as key_file:
        private_key = key_file.read()
    access_token = jwt.encode(payload, private_key, algorithm='RS256')  # 编码
    return access_token


# @auth_router.post("/register-client")
# def register_client(client: str):
#     if client.client_id in clients_db:
#         raise HTTPException(status_code=400, detail="客户端已注册")
#     clients_db[client.client_id] = get_password_hash(client.client_secret)
#     return {"message": "客户端注册成功"}


@auth_router.post("/oauth/token")
async def token(request: Request,
                grant_type: str = Form(...),
                scope: str = Form(None),
                code: str = Form(None),
                refresh_token: str = Form(None),
                code_verifier: str = Form(None),
                client_id: str = Form(None),
                client_secret: str = Form(None)):
    expire = datetime.utcnow() + timedelta(minutes=60 * 24 * 8)
    payload = {
        "exp": expire,
        "grant_type": "client_credentials",
        "client_id": 'Aybonk9RoG1I6YzTLKUDnPXU647rtJymig0I2PPj',
        "client_secret": 'fNPvjFbZv6Q0IUwE4o2QAHAWjtdlQbgO75RjU3IbKEdythlKmUu3ZShlO8juOhsxCbE7U9gAgXQTbUMsoXt5YrshAt2CwARSz63T5OfnbhwPNl8HtsdqfG2HMFRjMaCK',
        "iss": 'http://172.24.1.42:8866/api/v1/frp',
        "openid": "audience",
        "audience": "openid",
        # "access_token": jwt.encode({'user_id': 1}, secret_key, algorithm="HS256"),
        "sub": '123'

    }
    if client_id is None:
        print(grant_type)
        return ''
    else:
        print(client_id)
        print(client_secret)
        access_token = create_access_token(payload)
        return {"access_token": access_token, "token_type": "bearer"}


@auth_router.get("/frp/token")
def exchange_token(request: Request,
                   grant_type: str = Form(...),
                   scope: str = Form(None),
                   code: str = Form(None),
                   refresh_token: str = Form(None),
                   code_verifier: str = Form(None),
                   client_id: str = Form(None),
                   client_secret: str = Form(None)):
    print(client_id)
    expire = datetime.utcnow() + timedelta(minutes=60 * 24 * 8)
    payload = {
        "exp": expire,
        "grant_type": "client_credentials",
        "client_id": 'Aybonk9RoG1I6YzTLKUDnPXU647rtJymig0I2PPj',
        "client_secret": 'fNPvjFbZv6Q0IUwE4o2QAHAWjtdlQbgO75RjU3IbKEdythlKmUu3ZShlO8juOhsxCbE7U9gAgXQTbUMsoXt5YrshAt2CwARSz63T5OfnbhwPNl8HtsdqfG2HMFRjMaCK',
        "iss": 'http://172.24.1.42:8866/api/v1/frp',
        "openid": "openid",
        "audience": ["openid"],
        # "access_token": jwt.encode({'user_id': 1}, secret_key, algorithm="HS256"),
        "sub": '123'

    }
    access_token = create_access_token(payload)
    return {"access_token": access_token, "token_type": "bearer"}


@auth_router.get("/frp/.well-known/openid-configuration")
async def openid_configuration():
    return {
        "issuer": "http://172.24.1.42:8866/api/v1/frp",
        "authorization_endpoint": "http://172.24.1.42:8866/api/v1/frp/auth",
        "token_endpoint": "http://172.24.1.42:8866/api/v1/frp/token",
        "userinfo_endpoint": "http://172.24.1.42:8866/api/v1/frp/userinfo",
        "jwks_uri": "http://172.24.1.42:8866/api/v1/frp/.well-known/jwks.json",
        "response_types_supported": ["code", "token"],
        "subject_types_supported": ["public"],
        "id_token_signing_alg_values_supported": ["RS256"]
    }


@auth_router.get("/frp/.well-known/jwks.json")
async def openid_configuration():
    public_key_json = get_jwks()
    return public_key_json
