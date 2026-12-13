import os
from functools import wraps

import jwt
from flask import request, jsonify, g
from jwt import PyJWKClient


KEYCLOAK_URL = os.getenv(
    "KEYCLOAK_URL",
    "http://localhost:8080",
)

KEYCLOAK_REALM = os.getenv(
    "KEYCLOAK_REALM",
    "meanwhile",
)

KEYCLOAK_ISSUER = (
    f"{KEYCLOAK_URL}/realms/{KEYCLOAK_REALM}"
)

KEYCLOAK_AUDIENCE = os.getenv(
    "KEYCLOAK_AUDIENCE",
    "meanwhile-frontend",
)

KEYCLOAK_JWKS_URL = os.getenv(
    "KEYCLOAK_JWKS_URL",
    f"{KEYCLOAK_ISSUER}/protocol/openid-connect/certs",
)

JWKS_CLIENT = PyJWKClient(KEYCLOAK_JWKS_URL)


def get_current_user():
    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Bearer "):
        return None, (
            jsonify({"error": "Missing or invalid Authorization header"}),
            401,
        )

    token = auth_header.split(" ", 1)[1]

    try:
        signing_key = JWKS_CLIENT.get_signing_key_from_jwt(token)

        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            issuer=KEYCLOAK_ISSUER,
            audience=KEYCLOAK_AUDIENCE,
            options={
                "require": ["exp", "iat", "sub", "iss", "aud"],
            },
        )

        return {
            "id": payload["sub"],
            "username": payload.get("preferred_username"),
            "email": payload.get("email"),
            "roles": payload.get("realm_access", {}).get("roles", []),
        }, None

    except jwt.PyJWTError:
        return None, (
            jsonify({"error": "Invalid or expired token"}),
            401,
        )


def require_auth(func):
    @wraps(func)
    def decorated(*args, **kwargs):
        user, error = get_current_user()

        if error:
            return error

        g.current_user = user

        return func(*args, **kwargs)

    return decorated
