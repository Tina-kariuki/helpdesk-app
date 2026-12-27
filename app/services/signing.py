import hashlib
import hmac
import json
import os


def sign_payload(payload: dict, secret: str | None = None) -> str:
    raw_secret = secret if secret is not None else os.environ.get("AUDIT_SIGNING_SECRET", "")
    key = raw_secret.encode("utf-8")
    if not key:
        raise ValueError("AUDIT_SIGNING_SECRET is not set")
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode("utf-8")
    return hmac.new(key, canonical, hashlib.sha256).hexdigest()


def verify_signature(payload: dict, signature: str, secret: str | None = None) -> bool:
    expected = sign_payload(payload, secret=secret)
    return hmac.compare_digest(expected, signature)