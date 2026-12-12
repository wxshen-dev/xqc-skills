# Repository instructions

## Product boundary

- This is a portable, Markdown-first Agent Skills collection. No app, backend, database, Docker, npm package, MCP server, runtime network service, telemetry or automatic installer in v0.1.
- A skill is an instruction workflow, not a new executable capability or guarantee. Do not imply that a host supports delegation, tools, hard budgets, or screenshots if unavailable.
- Keep the release repository lean. Internal design briefs, prompts, temporary plans, transcripts, local artifacts and credentials belong outside it. No duplicated installed copies under `.agents/skills` or `.claude/skills` in the release tree. Initialize and publish ONLY this directory, not its parent or the full starter archive. Public files are README.md, README.zh-CN.md, LICENSE, AGENTS.md, CHANGELOG.md, .gitignore, the two curated docs, eight canonical skill entrypoints and their references, examples/README.md, evals/README.md, evals/cases.json, evals/validate.py, assets/banner.svg and the user-supplied robot assets/hero.png. The earlier human-likeness image remains private. The current Hero uses stylized robots without human likeness or Pepe; its OPEN SOURCE badge has a GitHub-like cat icon and it uses xQc/AI product names as text. Check those specific references and illustrative UI claims before staging. Keep `codex-handoff/`, plans, prompts, working notes, generated handoffs, raw evaluation output, logs, caches, private configuration and credentials outside version control. Any new public file needs a stated purpose and an explicit update to the release allowlist. Do not use `git add .` or `git add -A` for first publication; stage only reviewed public paths. Inspect `git rev-parse --show-toplevel`, `git diff --cached --name-only` and the full staged diff before a commit, and inspect tracked files before push.

## Architecture

- `skills/<name>/SKILL.md` is the single authoritative entrypoint. `name` matches its directory; use lowercase kebab-case and portable `name`/`description` YAML. Add narrowly scoped `references/` only if loaded by the workflow. Meme-themed filenames are allowed only for supporting files; never rename `SKILL.md`.
- `docs/MEME_ORIGINS.md` is the attribution ledger. Classify direct verified quote, reported phrase, community meme, or project-created branding. A title or secondary source does not prove a verbatim quote. Prefer primary clips with timestamps when actually verified. Do not download or redistribute clips or use someone else's likeness/logo without permission.
- `docs/SKILL_CATALOG.md` describes intended behaviors and non-goals. `examples/` contains illustrative prompts, not fake executed logs. `evals/` contains behavioral case data and local structural validator. `assets/` contains the original SVG banner and the user-supplied robot Hero. Inspect the full image before staging; review the GitHub-like icon, named products and simulated UI/status labels during final release review.
- Keep README English-first and Chinese summary synchronized. Do not invent stars, downloads, testimonials, benchmarks or affiliation. The user-specified target owner is `wxshen-dev`; verify the repository exists before claiming the install command works.

## Instruction quality

Each skill must specify activation, decision rules, concrete steps, capability fallback, scope boundaries and evidence-based output. Prefer progressive disclosure; keep SKILL.md readable and references small. Do not repeat the same checklist across many files. Never instruct agents to bypass approvals, remove user changes, reveal secrets, or claim unrun checks passed. No unbounded delegation or retries. Do not introduce unrelated work.

## Verification

Run `python evals/validate.py` from repo root; it uses only Python standard library. Review the source ledger, all eight skills and examples. Run real host install/discovery and positive/negative behavior tests before declaring compatibility. Mark missing tools or checks NOT RUN. Review the final git diff and ensure the publish tree excludes the outer handoff bundle. No push, release or remote creation without owner authorization.
