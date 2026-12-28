# AI Marketing Workflow Automation

Synthetic-data learning project built to prepare for this internship application. Not production or employer work, and no real company or customer data is used.

## Problem
Human approved ai workflow that classifies marketing operations requests, drafts next actions, routes approvals and writes an audit trail.

## Approach
- Deterministic standard library Python with explicit validation, transparent rules and auditable outputs.
- Edge cases are flagged rather than silently dropped, so a reviewer can see why a record or decision changed.
- Demo data is invented and small enough to verify by hand.

## Architecture
```mermaid
flowchart LR
 A[Synthetic input records] --> B[Validation and normalisation]
 B --> C[Core rules and scoring]
 C --> D[Decision ready summary]
 B --> E[Flags and audit trail]
 C --> F[Monitoring metrics]
```

## Run
`python3 main.py` and `python3 -m unittest -v` or `make test`.

## Metrics and monitoring
Output completeness, flagged rate, decision counts and repeatability. In a real deployment: freshness, error rate, latency, drift in input mix and alert thresholds reviewed weekly.
