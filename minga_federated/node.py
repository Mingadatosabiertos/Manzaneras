"""A cooperative node: holds its records locally and answers aggregate queries only."""

from collections import Counter
from dataclasses import dataclass, field

from .audit import AuditLog
from .consent import ConsentPolicy


@dataclass
class NodeAnswer:
    node: str
    status: str  # "ok" or "refused"
    counts: dict = field(default_factory=dict)
    suppressed_any: bool = False


class CooperativeNode:
    def __init__(self, name, records, policy=None):
        self.name = name
        self._records = list(records)  # never leaves the node
        self.policy = policy or ConsentPolicy()
        self.audit = AuditLog()

    def count_by(self, field_name, requester):
        """Return counts per value of `field_name`, if consent allows it."""
        if not self.policy.permits(field_name):
            self.audit.record(
                self.name, "query_refused", {"field": field_name, "requester": requester}
            )
            return NodeAnswer(self.name, "refused")

        raw = Counter(r[field_name] for r in self._records if field_name in r)
        released = {}
        suppressed_any = False
        for value, count in raw.items():
            if count < self.policy.min_cell_size:
                suppressed_any = True  # do not reveal which cell or how big
            else:
                released[value] = count

        self.audit.record(
            self.name,
            "query_answered",
            {"field": field_name, "requester": requester, "cells_released": len(released)},
        )
        return NodeAnswer(self.name, "ok", released, suppressed_any)
