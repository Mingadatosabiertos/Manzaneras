"""Consent policy set by each cooperative for its own data."""

from dataclasses import dataclass, field


@dataclass
class ConsentPolicy:
    """What a cooperative is willing to share, and under which conditions.

    allowed_fields: fields that may be queried in aggregate form.
    min_cell_size: groups smaller than this are never released.
    """

    allowed_fields: set = field(default_factory=set)
    min_cell_size: int = 5
    revoked: bool = False

    def permits(self, field_name):
        return (not self.revoked) and field_name in self.allowed_fields

    def grant(self, field_name):
        self.allowed_fields.add(field_name)

    def revoke_field(self, field_name):
        self.allowed_fields.discard(field_name)

    def revoke_all(self):
        """Withdraw all consent immediately."""
        self.revoked = True
