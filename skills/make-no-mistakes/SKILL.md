---
name: make-no-mistakes
description: "Verify code changes against acceptance criteria with concrete evidence. Use for explicit make no mistakes requests, pre-release checks, bug fixes, or requests for rigorous verification. Do not activate for casual questions or automatically perform unrelated changes."
---

# MAKE NO MISTAKES.

## Mission
A confident statement is not a test. Verify the requested behavior without promising perfection.

## Procedure
1. Read applicable repository instructions and inspect the relevant diff, baseline status, and existing test conventions. Preserve unrelated changes.
2. Identify concrete acceptance criteria, affected paths, and risks. If criteria are missing, derive only what the request and code support and label assumptions. Choose the smallest sufficient checks; distinguish observed defects from hypotheses.
3. Load [STOP-TELLING-ME-IT-WORKS](references/STOP-TELLING-ME-IT-WORKS.md). Select relevant checks, not every check mechanically.
4. Run available focused tests and suitable lint, type, build, integration or UI checks. For each, record the actual command or action, exit/result and limitation. A passing build is not proof of runtime or visual behavior. If a command fails before its test runner starts because a tool, fixture or dependency is missing, report the command failure and mark the test suite NOT RUN; do not label the tests themselves FAIL. If a check cannot be attempted, mark it NOT RUN with a reason.
5. When implementation is authorized, fix confirmed in-scope defects and add focused regression tests. In review-only mode, report findings without editing. Never delete or weaken tests to force a pass.
6. Re-run relevant checks after changes, inspect the final diff for unrelated edits, and report unresolved risks. Do not claim zero defects.

## Final response
Use concise sections: `MAKE NO MISTAKES` (criteria and changes), `SHOW ME THE EVIDENCE` (check / result / evidence), `STILL NOT VERIFIED` (risks, blockers, next action). Keep the meme heading optional if the user requests a formal tone.
