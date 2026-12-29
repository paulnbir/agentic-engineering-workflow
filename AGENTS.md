# Engineering guardrails

## Engineering quality
- Preserve correctness, security, compatibility, and project invariants.
- Follow project architecture, conventions, and language/framework idioms.
- Apply Clean Code, SOLID, KISS, DRY, and YAGNI pragmatically: prefer clear
  names, explicit contracts, cohesive responsibilities, and simple solutions.
- Avoid premature abstractions, unnecessary indirection, and unrelated refactors.
- Do not blindly copy defects; flag material conflicts and propose scoped alternatives.
- Resolve consequential ambiguity; plan and investigate in proportion to risk.

## Verification
- Use evidence; fix root causes rather than masking symptoms.
- Prefer deterministic tools, targeted checks and structured diagnostics.
- Broaden verification when risk or findings warrant it; report actual results
  and important checks not run. Stop when acceptance criteria are satisfied.

## Execution
- Keep one owner by default. Do not delegate without explicit user authorization.
- When authorized, prefer one bounded worker, minimal relevant context and
  non-overlapping work. No recursive delegation or redundant review/test runs.
- Do not repeat discovery, implementation or verification without new evidence.
- Use repository-specific instructions for build, test, architecture and constraints.
