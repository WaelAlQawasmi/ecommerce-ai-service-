import os
from typing import Any, Dict, Optional

import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import get_settings

settings = get_settings()

bearer_scheme = HTTPBearer(auto_error=False)


class AuthService:
    def __init__(self) -> None:
        self.public_key = settings.auth_public_key or os.getenv("AUTH_PUBLIC_KEY", "")

    def decode_token(self, token: str) -> Dict[str, Any]:
        if not self.public_key:
            raise HTTPException(status_code=500, detail="Auth public key not configured")

        try:
            audience = None
            if settings.auth_issuer:
                audience = settings.auth_issuer

            payload = jwt.decode(
                token,
                self.public_key,
                algorithms=[settings.auth_algorithm],
                options={
                    "verify_signature": True,
                    "verify_exp": True,
                    "verify_iat": True,
                    "verify_nbf": True,
                    "require": ["exp", "iat", "nbf", "sub"],
                    "verify_aud": False,
                    "verify_iss": False,
                },
            )
            if "roles" not in payload and "role" not in payload:
                raise jwt.MissingRequiredClaimError("roles")
            return payload
        except Exception as exc:  # pragma: no cover - defensive
            raise HTTPException(status_code=401, detail="Invalid or expired token") from exc


auth_service = AuthService()


async def get_current_user(
    request: Request,
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme),
) -> Dict[str, Any]:
    if not credentials:
        raise HTTPException(status_code=401, detail="Missing bearer token")

    token = credentials.credentials
    payload = auth_service.decode_token(token)
    request.state.user = payload
    return payload


def require_roles(*allowed_roles: str):
    async def dependency(user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
        roles = user.get("roles") or user.get("role") or []
        if isinstance(roles, str):
            roles = [roles]
        if not set(allowed_roles).intersection(roles):
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

    return dependency
