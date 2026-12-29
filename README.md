# Practical agent-assisted engineering

**Pavel Biriukov · Senior Backend Engineer & Technical Lead**

I regularly use Codex, Claude Code and Antigravity in my development work. This repository presents a sanitized sample of the guardrails I use specifically with Codex. It is a small engineering case study, not a universal agent framework or a benchmark.

## How I develop new features

I use specification-driven development (SDD) for new functionality in my current backend work.

1. **Requirements.** Review the supplied requirements, or formulate them if they are missing.
2. **Specification.** Use an AI agent to turn those requirements into a specification.
3. **Review.** Check and refine the specification before moving to implementation.
4. **Implementation.** Use the reviewed specification to guide agent-assisted development.

I can use different agents at different stages, including agents from different vendors. The reviewed specification gives them a shared reference, rather than making the process dependent on a single agent session. This is my working approach, not a claim of using a particular SDD framework.

## The problem

My experiments described here focused specifically on Codex. I initially experimented with a hierarchical setup that selected models, routed tasks to specialized workers, and added review stages. It looked systematic, but in practice unnecessary fan-out consumed the available usage budget quickly. More agents did not inherently mean better results.

I moved toward a leaner baseline. The main agent owns a task; specialized instructions are used only where they help. Independent delegation is a deliberate decision based on scope, risk, available context and expected value.

## What I use now

| Artifact | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Shared engineering and verification guardrails, with no project-specific secrets. |
| [Architecture review](skills/architecture-review/SKILL.md) | Review changes to service boundaries, events, transactions, persistence or security. |
| [Engineering debugging](skills/engineering-debugging/SKILL.md) | Reproduce failures, distinguish evidence from hypotheses, fix root causes. |
| [Controlled delegation](skills/controlled-delegation/SKILL.md) | Scope one explicitly authorized worker; avoid recursive fan-out and redundant work. |
| [config.example.toml](config.example.toml) | The v6.0.1 baseline configuration, not a universal recommendation for every Codex release. |
| [Configuration migration excerpt](examples/config_migration.py) | Pure TOML transformation extracted from my applied migration; no file writes or deletion. |
| [Fixture tests](tests/test_config_migration.py) | Reproducible checks of the public excerpt on synthetic data. |

The full migration used in my environment manages configuration, instructions and skills across macOS and Linux. For this public sample I have removed filesystem operations, historical fingerprints and personal or project-specific settings. The example configuration is disabled for parallel workers by default; delegation can be enabled deliberately when justified and supported by the runtime.

## Why engineering judgment still matters

I apply the same engineering principles whether a human or an agent writes the code:

1. **Understand requirements and project constraints.** Use the existing architecture and language conventions rather than impose a generic pattern.
2. **Scale the effort to the risk.** A small local fix does not need a hierarchy of analysts and reviewers. A consequential change may need architecture review and independent evidence.
3. **Control context and ownership.** Clear scope, contracts, evidence and stop conditions matter more than the number of agents.
4. **Validate the result.** A passing test is not enough if the test does not reflect the requirement. Use appropriate tests, static analysis and review; report what was not checked.
5. **Learn from failures.** When an agent repeatedly fails, investigate the cause: missing context, weak validation, ambiguous instructions or a poor task boundary. Improve the underlying workflow.

## A concrete engineering decision: migrating the agent setup safely

The configuration migration itself is an example of applying those principles to tooling. Updating the agent configuration should not silently change unrelated MCP settings, custom skills, project trust settings or other user-defined configuration.

My migration calculates an expected parsed TOML document independently of its conservative text edits, then compares the resulting parsed configuration with that expectation. If the structure is ambiguous, it stops rather than guessing. The full script also previews its changes, verifies old managed components before removal, preserves changed settings when appropriate, and checks the result.

The public excerpt is deliberately pure: it transforms input text into output text without touching the filesystem. Its fixture tests exercise:
- preservation of unrelated settings;
- idempotence;
- refusal of ambiguous or unverified configurations;
- preserving the existing model when requested.

Run the sample with Python 3.11 or later:

```sh
python3 -m unittest discover -s tests -v
```

The public excerpt is a reproducible illustration of the migration logic, not the full installer. The fixture tests verify specific behaviors, not overall agent effectiveness.

## Example of applying the workflow to backend work

Consider a service that must announce a data change to another service only after a successful database transaction. The key requirement is the business invariant: a rolled-back change must not announce success. It is not sufficient to generate a message publisher or have a unit test that merely checks whether it was called.

I would use the architecture-review skill to inspect the actual persistence and messaging contracts, then choose a project-appropriate approach and add tests for both commit and rollback behavior. If reliable delivery after commit is also required, failure and retry semantics must be considered separately; a transactional outbox may be appropriate, but is not automatically necessary.

This is an illustrative, generalized example of the kind of integration problem I work with. It contains no client code.

## Limits and next steps

I do not claim a fixed productivity multiplier, measured token savings, or an advantage for every workload. Results depend on task type, tooling, model capabilities and the quality of the existing codebase. I would evaluate future changes using task completion quality, reproducible regressions, rework, elapsed time and actual resource usage where available.

The actual guardrails baseline was adopted in December 2026. The public excerpt and accompanying fixtures were prepared for review with AI assistance. I am responsible for the engineering decisions, validation and use of the workflow.
