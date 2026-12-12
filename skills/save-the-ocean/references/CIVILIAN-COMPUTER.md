# CIVILIAN COMPUTER

Project-created resource-control template inspired by the stream's machine and cost concerns.

- Default: one small change batch; targeted searches before reading whole trees; ignore generated/vendor artifacts unless relevant.
- Concurrency: choose sequential for small tasks; use at most a few independent workers by default, and respect explicit user limits. Never claim a hard limit without host enforcement.
- Retry: after a repeated identical failure, inspect the error and change strategy; stop rather than looping.
- Cost: use host-provided telemetry if exposed; never guess token counts or dollar savings. Do not claim environmental impact reduction.
- Performance tests: use local, authorized, bounded workloads and stop on resource pressure. Never target production or third-party infrastructure without authorization.
- Quality floor: retain necessary regression tests and acceptance checks. Efficiency is not permission to ignore failures.
- Stop criteria: desired behavior verified, blocker needs human input, or next action would exceed scope/budget.
