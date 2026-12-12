# I WANT YOU TO SCOLD THEM

Project-created review label inspired by agent-critique clips; not a verified transcript.

## Challenge checklist (choose relevant items)
- Correctness: trace actual input/output, invariants, failure and boundary cases; check for stubs or silently swallowed errors.
- Requirements: compare each material claim with the user's criteria. Look for fake completion, unused controls, placeholder data, ignored references, and missing responsive states. For visual claims, inspect rendered evidence if available.
- Security: inspect trust boundaries, authorization and secret handling; no unsafe external probing.
- Data and performance: trace query cardinality and loops; investigate N+1 patterns, unbounded reads, expensive repeated work. Do not claim measured latency without measurements.
- Maintainability: identify concrete regression risk, duplication or unnecessary dependencies, not stylistic nitpicks.
- Counterevidence: check whether caching, batching, upstream validation or framework behavior invalidates a suspected issue. Drop disproved findings.

## Finding format
- Severity: blocker / high / medium / low, based on impact and likelihood.
- Location and evidence: actual file:line, reproducible steps or supplied design artifact.
- Impact and confidence: distinguish confirmed behavior from suspicion.
- Minimal remedy and verification: propose, do not apply by default.

Independent reviewer prompt: inspect only the assigned area; return evidence-backed findings and limitations; do not edit files. The coordinator deduplicates and checks evidence before reporting. Self-review is explicitly labeled if independent delegation is unavailable.
