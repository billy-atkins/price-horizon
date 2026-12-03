import hashlib
import hmac
from decimal import Decimal, InvalidOperation
from pathlib import Path

import simplejson as json


# @app-spec specs/application/technical/environments.md § Environments § Local
def unique_members(pairs):
    obj = {}
    for name, value in pairs:
        if name in obj:
            raise ValueError("duplicate JSON member")
        obj[name] = value
    return obj


# @app-spec specs/application/technical/environments.md § Environments § Local
def parse_json(data):
    try:
        return json.loads(
            data,
            use_decimal=True,
            parse_int=Decimal,
            allow_nan=False,
            object_pairs_hook=unique_members,
        )
    except InvalidOperation as exc:
        raise ValueError("Invalid JSON number") from exc


# @app-spec specs/application/technical/environments.md § Environments § Local
def input_key(value):
    if isinstance(value, dict):
        return ("object", tuple(sorted((k, input_key(v)) for k, v in value.items())))
    if isinstance(value, list):
        return ("array", tuple(input_key(v) for v in value))
    if isinstance(value, Decimal):
        # A normalized decimal tuple preserves every digit regardless of the active math context.
        sign, digits, exponent = value.as_tuple()
        if not any(digits):
            return ("number", 0, "0", 0)
        significant = "".join(map(str, digits)).rstrip("0")
        return ("number", sign, significant, exponent + len(digits) - len(significant))
    if value is None:
        return ("null",)
    return ("boolean" if isinstance(value, bool) else "string", value)


# @app-spec specs/application/technical/rest-api-style-guide.md § REST API Style Guide § Credentials and errors § Request evaluation
def safe_input_id(key, secret):
    canonical = json.dumps(key, ensure_ascii=True, separators=(",", ":")).encode()
    return hmac.new(secret, canonical, hashlib.sha256).hexdigest()


# @app-spec specs/application/technical/environments.md § Environments § Local
def valid_envelope(obj, payload):
    return (
        isinstance(obj, dict)
        and set(obj) == {"model", "version", payload}
        and all(
            isinstance(obj[k], str) and obj[k].strip() for k in ("model", "version")
        )
        and isinstance(obj[payload], dict)
    )


# @app-spec specs/application/technical/environments.md § Environments § Local § Local fixture readiness
def load_collection(path: Path):
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise ValueError("Missing or unreadable file") from exc
    try:
        pairs = parse_json(data)
        if not isinstance(pairs, list):
            raise TypeError()
        for pair in pairs:
            if not isinstance(pair, dict) or set(pair) != {"request", "response"}:
                raise ValueError()
            request, response = pair["request"], pair["response"]
            if not valid_envelope(request, "inputs") or not valid_envelope(
                response, "outputs"
            ):
                raise ValueError()
            if any(request[k] != response[k] for k in ("model", "version")):
                raise ValueError()
    except (ValueError, TypeError, RecursionError) as exc:
        raise ValueError("Malformed collection or pair") from exc
    if len(pairs) != 50:
        raise ValueError("Incorrect collection size")
    table = {}
    for pair in pairs:
        req = pair["request"]
        key = (req["model"], req["version"], input_key(req["inputs"]))
        if key in table:
            raise ValueError("Duplicate request key")
        table[key] = pair["response"]
    return table
