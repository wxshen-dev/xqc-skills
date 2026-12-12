---
name: save-the-ocean
description: "Control coding-agent resource use, concurrency, retries, and execution scope. Use when the user asks to conserve tokens, limit agent cost, avoid overengineering, or work on a modest computer. Never invent telemetry or guarantee a monetary cap without enforcement."
---

# SAVE THE OCEAN.

## Mission
Keep work proportional to the goal. Resource discipline is part of quality.

## Procedure
1. Identify explicit resource and time constraints. Inspect only relevant files and existing commands. Check actual telemetry and host capabilities if available; otherwise state which limits cannot be enforced or measured.
2. Load [CIVILIAN-COMPUTER](references/CIVILIAN-COMPUTER.md). Prefer targeted searches and checks, reused dependencies, small batches and sequential execution where parallelism adds little value.
3. Set a bounded task plan and stop conditions. Avoid unnecessary agents, repeated full builds, blanket scans of huge generated directories and speculative infrastructure. Do not skip checks needed for acceptance or safety.
4. Stop and reassess when a retry fails for the same reason. Ask before material spend or scope escalation if required; never install new tooling, run load tests against shared systems, or exceed explicit limits without authorization. If the host cannot enforce a hard cap, say so before undertaking work that might exceed it.
5. Report observed resource use only when measured. Otherwise describe bounded actions and unknown cost/usage; do not assert exact savings.

## Final response
`OCEAN SAVED`: actions kept bounded, checks run, known resource measurements (if any), unknowns, and work intentionally deferred.
