import hashlib
import json
import os
import secrets
from datetime import datetime, timedelta, timezone

APP_NAME = "BLACKTS"
VALIDITY_DAYS = 30
LICENSE_FILE = os.path.join(os.path.expanduser("~"), ".black_ts_license.json")
LICENSE_SALT = "BLACKTS-30-DAY-V1"

def _key_digest(key: str) -> str:
    return hashlib.sha256((LICENSE_SALT + key).encode("utf-8")).hexdigest()

def generate_key() -> str:
    # Example activation-key format. Keep the actual issued key private.
    a = secrets.token_hex(2).upper()
    b = secrets.token_hex(2).upper()
    c = secrets.token_hex(2).upper()
    return f"BLACKTS-30-{a}-{b}-{c}"

def activate(key: str) -> bool:
    key = key.strip().upper()
    if not re_valid(key):
        return False
    data = {
        "key_hash": _key_digest(key),
        "activated_at": datetime.now(timezone.utc).isoformat(),
        "valid_until": (datetime.now(timezone.utc) + timedelta(days=VALIDITY_DAYS)).isoformat(),
    }
    with open(LICENSE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return True

def re_valid(key: str) -> bool:
    parts = key.split("-")
    return (
        len(parts) == 5 and parts[0] == "BLACKTS" and
        parts[1] == "30" and
        all(len(x) == 4 and all(c in "0123456789ABCDEF" for c in x) for x in parts[2:])
    )

def status():
    if not os.path.exists(LICENSE_FILE):
        return False, "No license activated."
    try:
        with open(LICENSE_FILE, encoding="utf-8") as f:
            data = json.load(f)
        valid_until = datetime.fromisoformat(data["valid_until"])
        now = datetime.now(timezone.utc)
        remaining = max(0, (valid_until - now).total_seconds())
        if remaining <= 0:
            return False, "License expired."
        days = int(remaining // 86400)
        hours = int((remaining % 86400) // 3600)
        return True, f"License active — {days} days {hours} hours remaining."
    except Exception:
        return False, "License data is invalid."

def is_activated():
    return status()[0]
