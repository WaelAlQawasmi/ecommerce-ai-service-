import importlib
import os
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient

from app.core import config as config_module


@pytest.fixture(scope="module")
def app():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )
    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    os.environ["AUTH_PUBLIC_KEY"] = public_pem.decode("utf-8")
    os.environ["AUTH_PRIVATE_KEY"] = private_pem.decode("utf-8")
    os.environ.setdefault("APP_ENV", "test")
    os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")

    config_module.get_settings.cache_clear()
    import app.core.security as security_module

    importlib.reload(security_module)

    from app.main import create_app

    return create_app()


@pytest.fixture(scope="module")
def client(app):
    with TestClient(app) as test_client:
        yield test_client


def create_test_token(sub: str, roles: list[str]) -> str:
    now = datetime.now(tz=timezone.utc)
    payload = {
        "sub": sub,
        "roles": roles,
        "iat": int(now.timestamp()),
        "nbf": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=30)).timestamp()),
    }
    private_key = os.environ["AUTH_PRIVATE_KEY"]
    return jwt.encode(payload, private_key, algorithm="RS256")
