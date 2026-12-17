# Privacy and data governance

This repository is a public demonstration of how Cooperativa Minga treats sensitive information. The rules below apply to everything published here.

## What is published

- **Aggregated survey tables** (folder `data/`), with the survey's own percentages and counts.
- **Source code** and **synthetic data** (folder `federated_demo/`).

## What is never published

- Individual survey responses or any record that could be linked to a person.
- Verbatim quotes, names, neighborhoods or other details that could identify a respondent or a person in a situation of violence.
- Conversations from the cooperative's conversational agent, or any data produced by it.
- Any dataset obtained from other organizations.

## Principles we are building toward

1. **Data stays with its owners.** Cooperatives keep their original databases. Shared analysis happens through aggregate queries, not data transfers.
2. **Consent is explicit and revocable.** Each cooperative decides which fields it makes available and can withdraw them at any time.
3. **Small groups are protected.** Results for groups smaller than a minimum size are suppressed.
4. **Every query leaves a trace.** Queries and refusals are recorded in a tamper-evident audit log.
5. **Open code, restricted data.** Code, protocols and standards are public. Access to data is governed by the cooperatives' rules.

## Known limitations

The proof of concept in `federated_demo/` uses minimum-group-size suppression. This is **not** a formal privacy guarantee such as differential privacy: repeated or overlapping queries could still reveal information. Strengthening this is part of the planned work. Until then, **do not use this code with real sensitive data.**

## Reporting a problem

If you believe something published here could expose a person, please open a private security advisory on this repository or contact the maintainers (see README). We will remove it first and investigate afterwards.
