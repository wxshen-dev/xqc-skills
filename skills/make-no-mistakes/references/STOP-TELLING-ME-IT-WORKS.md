# STOP TELLING ME IT WORKS

Project-created heading inspired by the community's verification jokes; not a verified xQc quotation.

Use only the checks applicable to the change:

- Behavior: normal input, boundary input, failure path, regression case. Check permissions and data integrity when affected.
- Frontend: actual rendered state, responsive layout, loading/empty/error states, keyboard interaction, and requested visual acceptance criteria. Do not treat a successful build as visual proof.
- Database: inspect query counts where possible, N+1 access patterns, pagination, relevant indexes and query plans. Do not run expensive or destructive production queries. Distinguish static findings from measured performance.
- Security: validate inputs and authorization, avoid printing secrets; use approved test fixtures.
- Reliability: retries, idempotency, timeout, cleanup and failure propagation when relevant.
- Verification evidence: command/action, scope, observed result, and artifact or file reference if available. Use PASS / FAIL / NOT RUN / NOT APPLICABLE. Report meaningful failures, not fabricated counts.

If the environment cannot run a check, say exactly why and provide the smallest reproducible command or manual step.
Separate an attempted command that failed to start its runner from test assertions that actually ran and failed. Record the former command failure, with the suite marked NOT RUN.
