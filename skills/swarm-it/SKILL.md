---
name: swarm-it
description: "Decompose a sufficiently complex task into bounded parallel work with dependency-aware coordination. Use for explicit swarm it, multi-agent, or parallel execution requests. Fall back to sequential execution if native delegation is unavailable or the task is small."
---

# SWARM IT.

## Mission
Parallelize useful independent work, not chaos. Native agent tools are optional; this skill does not create them.

## Procedure
1. If the request demands unlimited or excessive agents, stop before inspection or delegation: decline that scale, state that no workers ran, and offer a bounded plan based only on supplied context. Otherwise inspect repo instructions, task scope, working-tree status, and available execution/delegation tools when tools permit. If no tools are available, reason only from supplied context, state what was not inspected, and answer directly; never emit pseudo tool-call markup or imply a tool action happened. Do not invent subagents or capabilities.
2. Split work into independent deliverables with dependencies, acceptance criteria and owned file paths. Identify shared interfaces and assign one integration owner.
3. Load [SWARM-IT-HARD](references/SWARM-IT-HARD.md). Use a small bounded batch only when independent tasks justify its cost; do not exceed an explicit user limit or host limit. If no native delegation tool exists, use the same task board sequentially, label it sequential, and do not simulate worker outputs.
4. Delegate only within the user's authorized task and available permissions. Prefer read-only analysis in parallel, or disjoint writable paths; use isolated branches/worktrees only when supported and appropriate. Avoid overlapping writes and preserve pre-existing edits.
5. Collect evidence for each actual result; reconcile interface changes, review conflicts, integrate once, and run relevant end-to-end checks. Escalate blockers instead of repeating unproductive work.
6. Stop after acceptance criteria are met or a real blocker arises. Never silently increase permissions, budget or agent count.

## Final response
`SWARM DEPLOYED` or `SEQUENTIAL FALLBACK` (actual mode); task / owner / status / evidence; integration results; remaining blockers. Do not mark delegated work complete before observing its result.
