import logging
import os
import secrets
from contextlib import asynccontextmanager
from http import HTTPStatus
from pathlib import Path
from typing import Annotated, Literal
from uuid import uuid4

import httpx
import jwt
import simplejson
from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import InvalidTokenError
from pydantic import BaseModel
from starlette.exceptions import HTTPException

from fixtures import (
    input_key,
    load_collection,
    parse_json,
    safe_input_id,
    valid_envelope,
)

LOCAL_FIXTURES = Path(__file__).parent / "fixtures" / "local-inference.json"
AUDIENCE = "pricehorizon-model-service"
PERMISSION = "inference.invoke"
bearer = HTTPBearer(auto_error=False)


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
class Problem(Exception):
    def __init__(self, status, code, title, detail=None, *, challenge=None, **fields):
        self.status = status
        self.body = dict(
            type=f"https://api.pricehorizon.example/problems/{code}",
            title=title,
            status=status,
            detail=detail or title,
            code=code,
            **fields,
        )
        self.challenge = challenge


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
def problem_response(request, problem):
    return JSONResponse(
        {**problem.body, "requestId": request.state.request_id},
        status_code=problem.status,
        media_type="application/problem+json",
        headers={"WWW-Authenticate": problem.challenge} if problem.challenge else {},
    )


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
def require_workload(
    request: Request,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
):
    if credentials is None:
        if request.headers.get("authorization"):
            raise Problem(
                401,
                "invalid-token",
                "Invalid access token",
                challenge='Bearer error="invalid_token"',
            )
        raise Problem(
            401, "unauthenticated", "Authentication required", challenge="Bearer"
        )
    try:
        token = credentials.credentials
        header = jwt.get_unverified_header(token)
        kid = header.get("kid")
        if header.get("alg") != "RS256" or not isinstance(kid, str) or not kid:
            raise InvalidTokenError()
        # The configured issuer supplies keys. The token never selects a key URL.
        keys = request.app.state.get_keys()
        key = next(
            (
                k
                for k in keys
                if k.key_id == kid
                and k.algorithm_name == "RS256"
                and k.public_key_use in (None, "sig")
            ),
            None,
        )
        if key is None:
            raise InvalidTokenError()
        claims = jwt.decode(
            token,
            key.key,
            algorithms=["RS256"],
            audience=AUDIENCE,
            issuer=request.app.state.issuer,
            options={"require": ["exp", "sub", "iss", "aud"]},
        )
    except InvalidTokenError:
        raise Problem(
            401,
            "invalid-token",
            "Invalid access token",
            challenge='Bearer error="invalid_token"',
        ) from None
    scope = claims.get("scope")
    caller = claims.get("azp")
    if (
        not isinstance(scope, str)
        or PERMISSION not in scope.split()
        or not isinstance(caller, str)
        or not caller
        or caller not in request.app.state.workloads
        or claims.get("inference_workload") != caller
        or not claims["sub"].strip()
    ):
        raise Problem(
            403,
            "insufficient-scope",
            "Inference permission required",
            challenge='Bearer error="insufficient_scope"',
        )


# @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
def key_source(url, local_identity_origin=None):
    endpoint = httpx.URL(url)
    if not endpoint.host or endpoint.userinfo:
        raise ValueError("Invalid signing-key URL")
    if endpoint.scheme != "https":
        origin = endpoint.copy_with(path="/", query=None, fragment=None)
        if (
            endpoint.scheme != "http"
            or not local_identity_origin
            or origin != httpx.URL(local_identity_origin).copy_with(path="/")
            or endpoint.host != "identity.dev.internal"
        ):
            raise ValueError(
                "Signing-key retrieval requires HTTPS outside local Aspire"
            )

    def fetch():
        try:
            response = httpx.get(
                endpoint, timeout=3, follow_redirects=False, trust_env=False
            )
            response.raise_for_status()
            return jwt.PyJWKSet.from_dict(response.json()).keys
        except httpx.HTTPError, jwt.PyJWTError, ValueError, KeyError:
            raise Problem(
                503, "identity-unavailable", "Identity provider unavailable"
            ) from None

    return fetch


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
def problem_schema(status):
    properties = {
        "type": {
            "type": "string",
            "format": "uri",
            "pattern": "^[A-Za-z][A-Za-z0-9+.-]*:",
        },
        "title": {"type": "string"},
        "status": {"type": "integer", "const": status},
        "detail": {"type": "string"},
        "code": {"type": "string"},
        "requestId": {"type": "string"},
    }
    if status == 422:
        for field in ("model", "version", "inputKey"):
            properties[field] = {"type": "string"}
    required = list(properties)
    properties["errors"] = {
        "type": "array",
        "items": {
            "type": "object",
            "required": ["code", "source"],
            "properties": {
                "code": {"type": "string"},
                "source": {
                    "type": "object",
                    "minProperties": 1,
                    "maxProperties": 1,
                    "additionalProperties": False,
                    "properties": {
                        "pointer": {
                            "type": "string",
                            "pattern": r"^(?:/(?:[^~/]|~[01])*)*$",
                        },
                        "parameter": {"type": "string"},
                    },
                },
            },
        },
    }
    return {"type": "object", "properties": properties, "required": required}


# @app-spec specs/application/technical/environments.md § Environments § Local
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
def envelope_schema(payload):
    return {
        "type": "object",
        "additionalProperties": False,
        "required": ["model", "version", payload],
        "properties": {
            "model": {"type": "string", "pattern": r"\S"},
            "version": {"type": "string", "pattern": r"\S"},
            payload: {"type": "object", "additionalProperties": True},
        },
    }


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
def reject_query(request: Request):
    if request.query_params:
        raise Problem(
            400,
            "unsupported-query",
            "Unsupported query parameters",
            errors=[
                {"code": "unsupported-parameter", "source": {"parameter": name}}
                for name in request.query_params
            ],
        )


# @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
class Ready(BaseModel):
    ready: Literal[True]


# @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
def create_app(path=LOCAL_FIXTURES, *, issuer=None, get_keys=None, workloads=None):
    @asynccontextmanager
    async def lifespan(app):
        app.state.issuer = issuer or os.environ["MODEL_ISSUER"]
        app.state.get_keys = get_keys or key_source(
            os.environ["MODEL_JWKS_URL"], os.getenv("MODEL_LOCAL_IDENTITY_ORIGIN")
        )
        app.state.workloads = frozenset(
            workloads if workloads is not None else os.getenv("MODEL_WORKLOADS", "").split(",")
        )
        app.state.diagnostic_key = secrets.token_bytes(32)
        try:
            app.state.collection = load_collection(path)
            app.state.failure = None
        except ValueError as exc:
            app.state.collection = None
            app.state.failure = str(exc)
        yield

    app = FastAPI(
        title="PriceHorizon Model Service", version="1.0.0", lifespan=lifespan
    )
    app.add_exception_handler(Problem, problem_response)

    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    @app.exception_handler(HTTPException)
    async def framework_problem(request, exc):
        status = HTTPStatus(exc.status_code)
        problem = Problem(
            status.value, status.name.lower().replace("_", "-"), status.phrase
        )
        response = problem_response(request, problem)
        response.headers.update(exc.headers or {})
        return response

    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    @app.middleware("http")
    async def correlate(request, call_next):
        request.state.request_id = str(uuid4())
        try:
            response = await call_next(request)
        except Exception:  # noqa: BLE001 -- redact unexpected failures at the HTTP boundary.
            response = problem_response(
                request, Problem(500, "internal-error", "Internal service error")
            )
        response.headers["X-Request-ID"] = request.state.request_id
        logging.getLogger("uvicorn.error").info(
            "requestId=%s status=%d", request.state.request_id, response.status_code
        )
        return response

    errors = {
        status: {
            "description": title,
            "content": {"application/problem+json": {"schema": problem_schema(status)}},
        }
        for status, title in [
            (400, "Malformed request"),
            (401, "Authentication required"),
            (403, "Insufficient permission"),
            (422, "Missing inference fixture"),
            (500, "Internal error"),
            (503, "Dependency unavailable"),
        ]
    }

    # @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    @app.get(
        "/ready",
        response_model=Ready,
        dependencies=[Depends(reject_query)],
        responses={code: errors[code] for code in (400, 500, 503)},
        openapi_extra={"security": []},
    )
    def ready():
        if app.state.failure:
            raise Problem(503, "fixtures-unavailable", app.state.failure)
        return {"ready": True}

    # @app-spec specs/application/technical/environments.md § Environments § Local
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
    # @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
    @app.post(
        "/inferences",
        dependencies=[Depends(require_workload), Depends(reject_query)],
        response_class=Response,
        responses={
            200: {
                "description": "Paired versioned model output",
                "content": {"application/json": {"schema": envelope_schema("outputs")}},
            },
            **errors,
        },
        openapi_extra={
            "x-credential-audience": AUDIENCE,
            "x-required-permission": PERMISSION,
            "requestBody": {
                "required": True,
                "content": {"application/json": {"schema": envelope_schema("inputs")}},
            },
        },
    )
    async def infer(request: Request):
        try:
            payload = parse_json(await request.body())
        except ValueError, UnicodeError, RecursionError:
            raise Problem(
                400, "invalid-inference-request", "Malformed inference request"
            ) from None
        if not valid_envelope(payload, "inputs"):
            invalid = []
            if isinstance(payload, dict):
                for field in ("model", "version", "inputs"):
                    value = payload.get(field)
                    valid = (
                        isinstance(value, dict)
                        if field == "inputs"
                        else isinstance(value, str) and value.strip()
                    )
                    if not valid:
                        invalid.append(
                            {
                                "code": "invalid-member",
                                "source": {"pointer": "/" + field},
                            }
                        )
                for name in sorted(set(payload) - {"model", "version", "inputs"}):
                    pointer = "/" + name.replace("~", "~0").replace("/", "~1")
                    invalid.append(
                        {"code": "unexpected-members", "source": {"pointer": pointer}}
                    )
            raise Problem(
                400,
                "invalid-inference-request",
                "Malformed inference request",
                errors=invalid,
            )
        if app.state.failure:
            raise Problem(503, "fixtures-unavailable", app.state.failure)
        key = input_key(payload["inputs"])
        model, version = payload["model"], payload["version"]
        paired = app.state.collection.get((model, version, key))
        if paired is None:
            raise Problem(
                422,
                "missing-inference-fixture",
                "Inference fixture missing",
                "No fixture matches this request.",
                model=model,
                version=version,
                inputKey=safe_input_id(key, app.state.diagnostic_key),
            )
        return Response(
            simplejson.dumps(paired, use_decimal=True), media_type="application/json"
        )

    return app


app = create_app()
