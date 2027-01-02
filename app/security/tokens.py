from datetime import datetime, timedelta, timezone
import jwt
from app.config.settings import settings


def _create_token(data: dict, token_type: str, lifetime: timedelta) -> str:
    """only used inside tokens module for creating token, don't use from othr modules"""
    expire = datetime.now(timezone.utc) + lifetime
    payload = {**data, "exp": expire, "type": token_type}
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def create_access_token(data: dict) -> str:
    """Create access token"""
    return _create_token(
        data, "access", timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )


def create_refresh_token(data: dict) -> str:
    """Create refresh token"""
    return _create_token(
        data, "refresh", timedelta(days=settings.REFRESH_TOKEN_EXPIRE_MINUTE)
    )


def decode_token(token: str, expected_type: str = "access") -> dict:
    """decode a jwt token, by default, it expects a access token"""
    payload = jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM],
        options={"require": ["exp", "sub", "type"]},
    )
    if payload["type"] != expected_type:
        raise jwt.InvalidTokenError("wrong token type!")
    return payload
