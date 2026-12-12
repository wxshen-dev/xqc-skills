---
name: fire-yourself
description: "Prepare a safe, evidence-based handoff between coding agents, models or sessions. Use when the user asks to fire yourself, switch from Claude to Codex, resume later, or hand off work. Do not uninstall, kill, deploy, push, or transfer secrets."
---

# FIRE YOURSELF.

## Mission
Make the next agent productive without making it repeat the whole conversation.

## Procedure
1. Establish the handoff destination and scope from the request. Inspect available repository status, relevant changes, plans, tests and instructions; separate observations from reported history.
2. Load [DONT-TALK-TO-ME-TALK-TO-HIM](references/DONT-TALK-TO-ME-TALK-TO-HIM.md). Capture objective, constraints, architecture, completed changes, exact working-tree state, checks, blockers, and next actions with paths. Mark each check that was never executed `NOT RUN`; keep it separate from checks that ran and failed.
3. Redact tokens, credentials, private user content and unnecessary log output. Do not send information outside the workspace. Do not expose secret values even if present in files.
4. If asked to save a file, use the user-designated path or a location allowed by repository instructions; otherwise return the handoff in the response. Keep private working notes outside a public release tree. Do not commit or change application code as a side effect.
5. Include a short paste-ready prompt for the next agent to read repository instructions, verify the current state and continue at the first incomplete task. Never claim a switch or live transfer occurred if it did not.

## Final response
`HANDOFF READY`: location (if written), unresolved checks and next-agent prompt. `YOU'RE HIRED`: next concrete action.
