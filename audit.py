"""Tamper-evident audit log: each entry includes the hash of the previous one."""

import hashlib
import json

_GENESIS = "0" * 64
_BODY_KEYS = ("seq", "actor", "action", "detail", "prev")


def _digest(body):
    return hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()


class AuditLog:
    def __init__(self):
        self.entries = []

    def record(self, actor, action, detail=None):
        prev = self.entries[-1]["hash"] if self.entries else _GENESIS
        body = {
            "seq": len(self.entries),
            "actor": actor,
            "action": action,
            "detail": detail or {},
            "prev": prev,
        }
        entry = {**body, "hash": _digest(body)}
        self.entries.append(entry)
        return entry

    def verify(self):
        """Return True if the chain is intact (no entry edited, removed or reordered)."""
        prev = _GENESIS
        for index, entry in enumerate(self.entries):
            body = {key: entry[key] for key in _BODY_KEYS}
            if entry["seq"] != index or entry["prev"] != prev:
                return False
            if _digest(body) != entry["hash"]:
                return False
            prev = entry["hash"]
        return True
