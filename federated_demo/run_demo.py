"""End-to-end demo with synthetic data.

Run from this folder:  python run_demo.py
"""

from minga_federated import ConsentPolicy, Coordinator, CooperativeNode
from minga_federated.synthetic import make_records


def show(title, result):
    print(f"\n== {title}")
    print(f"field: {result.field}")
    for value, count in sorted(result.counts.items()):
        print(f"  {value:<24} {count}")
    print(f"participating: {result.participating}")
    print(f"refused:       {result.refused}")
    if result.some_cells_suppressed:
        print("note: some small groups were suppressed to protect privacy")


def main():
    # Three cooperatives with different sizes and different consent choices.
    coop_a = CooperativeNode(
        "cooperative_a",
        make_records(60, seed=1),
        ConsentPolicy({"tenure_band", "first_contact_route"}, min_cell_size=5),
    )
    coop_b = CooperativeNode(
        "cooperative_b",
        make_records(35, seed=2),
        ConsentPolicy({"tenure_band", "first_contact_route"}, min_cell_size=5),
    )
    # A very small cooperative: its small groups will be suppressed.
    coop_c = CooperativeNode(
        "cooperative_c",
        make_records(9, seed=3),
        ConsentPolicy({"first_contact_route"}, min_cell_size=5),
    )
    coordinator = Coordinator([coop_a, coop_b, coop_c])

    show("1. Query: tenure_band (cooperative_c has not consented to this field)",
         coordinator.count_by("tenure_band"))
    show("2. Query: first_contact_route", coordinator.count_by("first_contact_route"))

    print("\n-- cooperative_b withdraws all consent --")
    coop_b.policy.revoke_all()
    show("3. Same query after withdrawal", coordinator.count_by("first_contact_route"))

    print("\n-- Audit logs --")
    for node in (coop_a, coop_b, coop_c, coordinator):
        print(f"{node.name}: {len(node.audit.entries)} entries, chain intact: {node.audit.verify()}")


if __name__ == "__main__":
    main()
