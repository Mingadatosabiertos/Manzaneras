"""Proof of concept: cooperative-governed federated aggregate queries.

Each cooperative keeps its records locally. A coordinator can only ask for
aggregate counts, and only for fields the cooperative has consented to share.
Uses synthetic data only. Not for production use.
"""

from .audit import AuditLog
from .consent import ConsentPolicy
from .coordinator import Coordinator, QueryResult
from .node import CooperativeNode, NodeAnswer

__all__ = [
    "AuditLog",
    "ConsentPolicy",
    "Coordinator",
    "QueryResult",
    "CooperativeNode",
    "NodeAnswer",
]
