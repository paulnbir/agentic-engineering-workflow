---
name: architecture-review
description: Assess consequential changes to service boundaries, APIs, events, persisted data, migrations, transactions, concurrency, or security controls. Not for routine local implementation.
---
# Architecture review

- Establish the actual project conventions, constraints, and affected contracts.
- Identify material invariants and failure modes, including compatibility,
  consistency, idempotency, concurrency, and rollback where relevant.
- Compare only credible alternatives. Favor a simple, reversible solution that
  fits the existing architecture; quantify tradeoffs when evidence exists.
- Distinguish facts from assumptions. Seek user input for unresolved consequential
  decisions rather than reopening settled design choices.
- Return a short recommendation, material risks, and verification criteria.
- Use the native Plan mode if a separate implementation plan is needed.
