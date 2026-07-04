import importlib
import os
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

from app.core import config as config_module


@pytest.fixture
def auth_module(monkeypatch):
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

    monkeypatch.setenv("AUTH_PUBLIC_KEY", public_pem.decode("utf-8"))
    monkeypatch.setenv("AUTH_PRIVATE_KEY", private_pem.decode("utf-8"))
    monkeypatch.setenv("APP_ENV", "test")

    config_module.get_settings.cache_clear()
    import app.core.security as security_module

    return importlib.reload(security_module)


def test_decode_token_accepts_single_role_claim(auth_module):
    now = datetime.now(tz=timezone.utc)
    payload = {
        "sub": "1",
        "role": ["customer"],
        "iat": int(now.timestamp()),
        "nbf": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=30)).timestamp()),
    }

    token = jwt.encode(payload, os.environ["AUTH_PRIVATE_KEY"], algorithm="RS256")

    decoded = auth_module.auth_service.decode_token(token)

    assert decoded["sub"] == "1"
    assert decoded["role"] == ["customer"]


def test_decode_token_accepts_token_with_audience_claim(auth_module):
    now = datetime.now(tz=timezone.utc)
    payload = {
        "sub": "1",
        "role": ["customer"],
        "aud": "auth-service",
        "iat": int(now.timestamp()),
        "nbf": int(now.timestamp()),
        "exp": int((now + timedelta(minutes=30)).timestamp()),
    }

    token = jwt.encode(payload, os.environ["AUTH_PRIVATE_KEY"], algorithm="RS256")

    decoded = auth_module.auth_service.decode_token(token)

    assert decoded["sub"] == "1"
    assert decoded["aud"] == "auth-service"
