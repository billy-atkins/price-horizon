"""Evidence digest for audit run."""

import hashlib
import json


def evidence_digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
