import json
import re
import time
from decimal import Decimal

import httpx
import jwt
import pytest
import simplejson
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator

from fixtures import input_key, parse_json
from service import AUDIENCE, LOCAL_FIXTURES, PERMISSION, create_app, key_source

ISSUER = "http://localhost:18480/realms/pricehorizon"


@pytest.fixture(scope="module")
def identity():
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    jwk = jwt.algorithms.RSAAlgorithm.to_jwk(key.public_key(), as_dict=True)
    public = jwt.PyJWK.from_dict({**jwk, "kid": "local", "alg": "RS256", "use": "sig"})

    def headers(**overrides):
        claims = {
            "iss": ISSUER,
            "aud": AUDIENCE,
            "sub": "test-workload",
            "azp": "query-inference",
            "inference_workload": "query-inference",
            "exp": int(time.time()) + 300,
            "scope": PERMISSION,
            **overrides,
        }
        token = jwt.encode(claims, key, algorithm="RS256", headers={"kid": "local"})
        return {"Authorization": "Bearer " + token}

    return public, headers


@pytest.fixture(scope="module")
def client(identity):
    with TestClient(create_app(issuer=ISSUER, workloads={"query-inference"}, get_keys=lambda: [identity[0]])) as http:
        yield http


# @app-spec specs/application/technical/environments.md § Environments § Local
# @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
def test_all_fixtures_at_http_boundary(client, identity):
    pairs = simplejson.loads(LOCAL_FIXTURES.read_bytes(), use_decimal=True)
    assert len(pairs) == 50
    headers = identity[1]()
    request_ids = set()
    for pair in pairs + list(reversed(pairs)):
        req = pair["request"]
        body = {
            "inputs": dict(reversed(list(req["inputs"].items()))),
            "version": req["version"],
            "model": req["model"],
        }
        response = client.post(
            "/inferences",
            content=simplejson.dumps(body, indent=2, use_decimal=True),
            headers={**headers, "Content-Type": "application/json"},
        )
        assert response.status_code == 200
        assert simplejson.loads(response.content, use_decimal=True) == pair["response"]
        request_ids.add(response.headers["X-Request-ID"])
    assert len(request_ids) == 100


# @app-spec specs/application/technical/environments.md § Environments § Local
# @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
@pytest.mark.parametrize(
    "change", ["model", "version", "array-order", "field", "type", "value"]
)
def test_independent_request_key_changes(client, identity, change):
    req = json.loads(LOCAL_FIXTURES.read_bytes())[0]["request"]
    inputs = req["inputs"]
    if change in ("model", "version"):
        req[change] = "absent"
    elif change == "array-order":
        inputs["observations"].reverse()
    elif change == "field":
        del inputs["currency"]
    elif change == "type":
        inputs["observations"][0]["value"] = str(inputs["observations"][0]["value"])
    else:
        inputs["observations"][0]["value"] += 7
    headers = identity[1]()
    first, second = [
        client.post("/inferences", json=req, headers=headers) for _ in range(2)
    ]
    problem = first.json()
    assert first.status_code == 422
    assert first.headers["content-type"] == "application/problem+json"
    assert problem["code"] == "missing-inference-fixture"
    assert (problem["model"], problem["version"]) == (req["model"], req["version"])
    assert len(problem["inputKey"]) == 64
    assert second.json()["inputKey"] == problem["inputKey"]
    assert (
        first.headers["X-Request-ID"]
        == problem["requestId"]
        != second.json()["requestId"]
    )
    assert inputs["market"] not in first.text


# @app-spec specs/application/technical/environments.md § Environments § Local
def test_json_identity_preserves_type_and_precision():
    assert input_key(parse_json("1.00")) == input_key(Decimal(1))
    assert input_key(parse_json("true")) != input_key(parse_json("1"))
    assert input_key(parse_json("1.000000000000000000000000000000001")) != input_key(
        Decimal(1)
    )
    assert input_key(parse_json('{"a":null}')) != input_key({})


# @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
# @app-spec specs/application/technical/project-structure.md § Project Structure § Contract Verification
@pytest.mark.parametrize(
    ("state", "diagnostic"),
    [
        ("missing", "Missing or unreadable file"),
        ("broken", "Malformed collection or pair"),
        ("invalid-pair", "Malformed collection or pair"),
        ("short", "Incorrect collection size"),
        ("short-duplicate", "Incorrect collection size"),
        ("duplicate", "Duplicate request key"),
        ("ready", None),
    ],
)
def test_readiness_and_precedence(tmp_path, identity, state, diagnostic):
    pairs = json.loads(LOCAL_FIXTURES.read_bytes())
    if state in ("short", "short-duplicate", "invalid-pair"):
        pairs.pop()
    if state in ("duplicate", "short-duplicate"):
        pairs[-1] = pairs[0]
    if state == "invalid-pair":
        pairs[-1]["response"]["version"] = "wrong"
    path = tmp_path / "fixtures.json"
    if state != "missing":
        path.write_text(
            "{" if state == "broken" else json.dumps(pairs), encoding="utf-8"
        )
    with TestClient(
        create_app(path, issuer=ISSUER, workloads={"query-inference"}, get_keys=lambda: [identity[0]])
    ) as client:
        response = client.get("/ready")
        if diagnostic:
            assert (
                response.status_code == 503 and response.json()["detail"] == diagnostic
            )
            assert (
                client.post(
                    "/inferences", json=pairs[0]["request"], headers=identity[1]()
                ).status_code
                == 503
            )
        else:
            assert response.status_code == 200 and response.json()["ready"]


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Credential and grant checks
def test_credentials_checked_before_request(client, identity):
    for overrides, status in [
        (None, 401),
        ({"aud": "other"}, 401),
        ({"iss": "another"}, 401),
        ({"exp": 0}, 401),
        ({"scope": ""}, 403),
        ({"inference_workload": None}, 403),
        ({"azp": "interactive"}, 403),
        ({"azp": "other", "inference_workload": "other"}, 403),
        ({}, 400),
    ]:
        headers = identity[1](**overrides) if overrides is not None else {}
        response = client.post("/inferences", content="{", headers=headers)
        assert response.status_code == status
        if status != 400:
            assert response.headers["WWW-Authenticate"].startswith("Bearer")


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
def test_openapi_declares_workload_contract(client):
    spec = client.get("/openapi.json").json()
    operation = spec["paths"]["/inferences"]["post"]
    assert spec["openapi"].startswith("3.1")
    assert operation["security"]
    assert operation["x-required-permission"] == PERMISSION
    assert operation["x-credential-audience"] == AUDIENCE
    assert "application/json" in operation["requestBody"]["content"]
    request_schema = operation["requestBody"]["content"]["application/json"]["schema"]
    for name in ("model", "version"):
        pattern = request_schema["properties"][name]["pattern"]
        assert re.search(pattern, " v1 ")
        assert not re.search(pattern, " \t ")
    miss = operation["responses"]["422"]["content"]["application/problem+json"][
        "schema"
    ]
    assert {"model", "version", "inputKey"} <= set(miss["required"])


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
def test_unsupported_query_after_authorization(client, identity):
    request = json.loads(LOCAL_FIXTURES.read_bytes())[0]["request"]
    url = "/inferences?extra%20field=one&extra%20field=two&version=wrong"
    assert client.post(url, json=request).status_code == 401
    assert (
        client.post(url, json=request, headers=identity[1](scope="")).status_code == 403
    )
    response = client.post(url, json=request, headers=identity[1]())
    assert response.status_code == 400
    assert response.json()["errors"] == [
        {"code": "unsupported-parameter", "source": {"parameter": name}}
        for name in ("extra field", "version")
    ]


# @app-spec specs/application/technical/stack.md § Technical Stack § Web transport
def test_signing_key_transport():
    local = "http://identity.dev.internal:8080"
    assert callable(key_source(local + "/certs", local))
    assert callable(key_source("https://issuer.example/certs"))
    for url, origin in [
        (local + "/certs", None),
        ("http://issuer.example/certs", local),
        ("http://issuer.example/certs", "http://issuer.example"),
        ("http://identity.dev.internal:8081/certs", local),
        ("http://identity@issuer.example/certs", local),
        ("file:///certs", None),
    ]:
        with pytest.raises(ValueError):
            key_source(url, origin)


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
@pytest.mark.parametrize(
    ("path", "status", "code"),
    [
        ("/absent", 404, "not-found"),
        ("/inferences", 405, "method-not-allowed"),
    ],
)
def test_framework_problems(client, path, status, code):
    response = client.get(path)
    problem = response.json()
    assert response.status_code == problem["status"] == status
    assert response.headers["content-type"] == "application/problem+json"
    assert problem["code"] == code
    assert problem["requestId"] == response.headers["X-Request-ID"]
    if status == 405:
        assert "POST" in response.headers["Allow"]


# @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
def test_readiness_contract(client):
    document = client.get("/openapi.json").json()
    operation = document["paths"]["/ready"]["get"]
    assert operation["security"] == []
    responses = operation["responses"]
    ref = responses["200"]["content"]["application/json"]["schema"]["$ref"]
    schema = document["components"]["schemas"][ref.rsplit("/", 1)[1]]
    assert schema["required"] == ["ready"]
    assert schema["properties"]["ready"]["const"] is True
    assert "application/problem+json" in responses["503"]["content"]
    bad = client.get("/ready?wrong=1")
    assert bad.status_code == 400
    assert bad.json()["errors"][0]["source"] == {"parameter": "wrong"}


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
def test_unexpected_members_use_json_pointers(client, identity):
    payload = {"model": "m", "version": "v", "inputs": {}, "": 1, "a~/b": 2}
    response = client.post("/inferences", json=payload, headers=identity[1]())
    assert response.status_code == 400
    assert [error["source"]["pointer"] for error in response.json()["errors"]] == [
        "/",
        "/a~0~1b",
    ]


# @app-spec specs/application/technical/environments.md § Environments § Continuous Integration
# @app-spec specs/application/technical/stack.md § Technical Stack § Release selection
def test_https_origins_keep_separate_cookie_state_across_redirects():
    first = httpx.URL("https://fixture.test:8443")
    second = httpx.URL("https://fixture.test:9443")
    requests = []

    def respond(request):
        requests.append((request.url, request.headers.get("cookie")))
        if request.url == first.join("/start"):
            return httpx.Response(
                302,
                headers={
                    "Location": str(second.join("/visit")),
                    "Set-Cookie": "session=first; Secure; Path=/",
                },
            )
        if request.url == second.join("/visit"):
            return httpx.Response(
                302,
                headers={
                    "Location": str(first.join("/return")),
                    "Set-Cookie": "session=second; Secure; Path=/",
                },
            )
        return httpx.Response(200)

    with (
        httpx.Client(transport=httpx.MockTransport(respond)) as first_client,
        httpx.Client(transport=httpx.MockTransport(respond)) as second_client,
    ):
        outbound = first_client.get(first.join("/start"))
        assert outbound.status_code == 302
        returning = second_client.get(outbound.headers["Location"])
        assert returning.status_code == 302
        assert first_client.get(returning.headers["Location"]).status_code == 200
        assert second_client.get(second.join("/again")).status_code == 200

    assert requests == [
        (first.join("/start"), None),
        (second.join("/visit"), None),
        (first.join("/return"), "session=first"),
        (second.join("/again"), "session=second"),
    ]


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors
# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Requests and retries
def test_published_schemas_validate_actual_problems(client, identity, tmp_path):
    paths = client.get("/openapi.json").json()["paths"]
    inference = paths["/inferences"]["post"]
    probe = paths["/ready"]["get"]
    headers = identity[1]()
    missing = {"model": "absent", "version": "v1", "inputs": {}}
    invalid_body = client.post("/inferences", json={}, headers=headers)
    invalid_query = client.get("/ready?extra=1")
    miss = client.post("/inferences", json=missing, headers=headers)
    with TestClient(
        create_app(tmp_path / "absent.json", issuer=ISSUER, get_keys=list)
    ) as unready:
        unavailable = unready.get("/ready")

    def validator(operation, status):
        schema = operation["responses"][str(status)]["content"][
            "application/problem+json"
        ]["schema"]
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema)

    for operation, status, response in [
        (inference, 400, invalid_body),
        (probe, 400, invalid_query),
        (inference, 401, client.post("/inferences", json=missing)),
        (
            inference,
            403,
            client.post("/inferences", json=missing, headers=identity[1](scope="")),
        ),
        (inference, 422, miss),
        (probe, 503, unavailable),
    ]:
        assert response.status_code == status
        assert response.headers["content-type"] == "application/problem+json"
        problem = response.json()
        assert problem["requestId"] == response.headers["X-Request-ID"]
        validator(operation, status).validate(problem)

    check = validator(inference, 400)
    valid = invalid_body.json()
    for field in ("type", "title", "status", "detail", "code", "requestId"):
        assert not check.is_valid({k: v for k, v in valid.items() if k != field})
        assert not check.is_valid({**valid, field: None})
    for changes in (
        {"type": "/relative"},
        {"status": "400"},
        {"status": 503},
        {"errors": "bad"},
    ):
        assert not check.is_valid({**valid, **changes})
    for source in (
        {},
        {"parameter": 1},
        {"field": "a"},
        {"pointer": "a"},
        {"pointer": "/a", "parameter": "a"},
    ):
        assert not check.is_valid(
            {**valid, "errors": [{"code": "invalid", "source": source}]}
        )
    assert check.is_valid({**valid, "extension": True})
    for field in ("model", "version", "inputKey"):
        partial = {k: v for k, v in miss.json().items() if k != field}
        assert not validator(inference, 422).is_valid(partial)
