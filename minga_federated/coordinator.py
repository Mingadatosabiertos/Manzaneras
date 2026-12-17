"""Coordinator: combines aggregate answers from nodes. It never sees raw records."""

from collections import Counter
from dataclasses import dataclass, field

from .audit import AuditLog


@dataclass
class QueryResult:
    field: str
    counts: dict
    participating: list = field(default_factory=list)
    refused: list = field(default_factory=list)
    some_cells_suppressed: bool = False


class Coordinator:
    def __init__(self, nodes, name="coordinator"):
        self.name = name
        self.nodes = list(nodes)
        self.audit = AuditLog()

    def count_by(self, field_name):
        self.audit.record(self.name, "query", {"field": field_name})
        total = Counter()
        participating, refused = [], []
        suppressed = False
        for node in self.nodes:
            answer = node.count_by(field_name, requester=self.name)
            if answer.status == "ok":
                total.update(answer.counts)
                participating.append(node.name)
                suppressed = suppressed or answer.suppressed_any
            else:
                refused.append(node.name)
        return QueryResult(field_name, dict(total), participating, refused, suppressed)
