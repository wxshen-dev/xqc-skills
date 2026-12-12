---
name: mega-cook
description: "Improve a meaningful deliverable beyond a minimal implementation through scoped alternatives, measurable quality checks and iteration. Use when asked to mega cook, raise quality, polish a frontend, or deeply improve a solution. Do not broaden scope or overengineer."
---

# MEGA COOK.

## Mission
Deliver a better result, not a larger codebase.

## Procedure
1. Inspect existing conventions and user-supplied reference material. Define the quality bar and mandatory requirements before editing.
2. Load [EFFORT-MAX](references/EFFORT-MAX.md). Compare two plausible approaches only where a meaningful decision exists; select based on the actual goals, effort, complexity and risks. For small tasks, skip unnecessary alternatives.
3. Implement the chosen approach end-to-end within scope. Prefer existing components, dependencies and patterns. Avoid speculative abstraction and unrelated refactors.
4. Inspect the actual result. For UI, render it when possible, compare against reference layout, typography, spacing, responsive behavior and functional states. For backend, verify behavior and measure a hotspot only when there is a concrete performance concern and a suitable fixture. Record what could not be inspected.
5. Iterate on the most material gaps, then run relevant checks. Stop when the defined bar is met or further work needs approval.

## Final response
`WHAT WE COOKED`: selected approach, improvements, concrete evidence; `NOT OVERCOOKED`: scope preserved, remaining limitations. Explicitly distinguish visual inspection from a build-only check.
