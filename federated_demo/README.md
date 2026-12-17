# Federated aggregate queries: proof of concept

A small, dependency-free Python demo of the core idea behind our proposal: **cooperatives keep their data, and still produce collective knowledge.**

> **Status: proof of concept, synthetic data only.** Not for production and not for real sensitive data (see limitations).

## What it demonstrates

| Mechanism | Where | What it does |
|---|---|---|
| Local custody | `node.py` | Each cooperative node holds its records and never sends them out. |
| Consent per field | `consent.py` | A cooperative chooses which fields can be queried and can withdraw consent at any time. |
| Small-group protection | `node.py` | Groups smaller than `min_cell_size` are suppressed. |
| Aggregate-only coordination | `coordinator.py` | The coordinator only receives counts and combines them. |
| Tamper-evident audit | `audit.py` | Queries and refusals are logged in a hash-chained log. Editing or deleting entries is detected. |

## Run it

Requires Python 3.9+ and nothing else.

```bash
python run_demo.py
python -m unittest discover -s tests -t . -v
```

The demo creates three synthetic cooperatives. One has not consented to a field, one withdraws all consent mid-run, and one is so small that its groups are suppressed.

## Limitations (important)

- **Suppression is not differential privacy.** Overlapping or repeated queries can still leak information. A real deployment needs query budgets or formal privacy mechanisms.
- **Single trusted coordinator.** The demo does not yet include authentication, encrypted transport or secure aggregation.
- **In-memory only.** No persistence, no network layer.
- **Synthetic data.** Distributions loosely resemble the public survey tables in `../data` but contain no real responses.

## Planned work

1. Co-design the data rules and consent protocol with cooperatives in participatory workshops.
2. Network layer and authentication between nodes.
3. Secure aggregation and a formal privacy mechanism.
4. Pilot with a small group of cooperatives, with a privacy and security review.
5. Publish the specification so that it can become a shared standard.
