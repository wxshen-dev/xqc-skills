"""Structural validation for this instruction-only starter; standard library only."""
from pathlib import Path
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"make-no-mistakes", "swarm-it", "mega-cook", "fire-yourself", "rageprompt", "save-the-ocean", "scold-them", "above-my-paygrade"}
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

required = {"README.md", "README.zh-CN.md", "LICENSE", "AGENTS.md", "CHANGELOG.md", "docs", "skills", "examples", "evals", "assets"}
check(required <= {p.name for p in ROOT.iterdir()}, "Missing required root entries")
allowed = required | {".git", ".gitignore", "local-results", "HANDOFF.md"}
check(not ({p.name for p in ROOT.iterdir()} - allowed), "Unexpected root entries")
actual = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
check(actual == EXPECTED, f"Unexpected or missing skill IDs: {actual ^ EXPECTED}")
for name in sorted(EXPECTED):
    entry = ROOT / "skills" / name / "SKILL.md"
    if not entry.is_file():
        errors.append(f"Missing {entry}")
        continue
    source = entry.read_text(encoding="utf-8")
    match = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", source)
    check(bool(match), f"Invalid starter frontmatter: {name}")
    if match:
        check(match[1] == name and len(name) <= 64 and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)), f"Invalid name: {name}")
        try:
            desc = json.loads(match[2])
            check(isinstance(desc, str) and 0 < len(desc) <= 1024, f"Invalid description: {name}")
        except (ValueError, TypeError):
            errors.append(f"Description is not a quoted string: {name}")
    check(len(source.splitlines()) < 500, f"Oversized skill: {name}")
    check("## Procedure" in source and "## Final response" in source, f"Missing workflow/output: {name}")
    refs = list((entry.parent / "references").glob("*.md"))
    check(len(refs) == 1, f"Expected one reference: {name}")
    for ref in refs:
        check(f"references/{ref.name}" in source, f"Unreferenced supporting file: {ref}")
    actual_files = {p.relative_to(entry.parent).as_posix() for p in entry.parent.rglob("*") if p.is_file()}
    expected_files = {"SKILL.md"} | {f"references/{ref.name}" for ref in refs}
    check(actual_files == expected_files, f"Unexpected or missing files in {name}: {actual_files ^ expected_files}")
for md in ROOT.rglob("*.md"):
    if any(part in {".git", "local-results"} for part in md.relative_to(ROOT).parts):
        continue
    src = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", src) + re.findall(r'<img[^>]+src="([^"]+)"', src):
        if target.startswith(("https://", "http://", "#", "mailto:")):
            continue
        local = (md.parent / unquote(target.split("#", 1)[0])).resolve()
        check(local.is_relative_to(ROOT.resolve()) and local.exists(), f"Broken or escaping link: {md.relative_to(ROOT)}: {target}")
try:
    ET.parse(ROOT / "assets/banner.svg")
except (ET.ParseError, OSError) as exc:
    errors.append(f"Invalid SVG: {exc}")
try:
    header = (ROOT / "assets/hero.png").read_bytes()[:24]
    check(header[:8] == b"\x89PNG\r\n\x1a\n" and header[12:16] == b"IHDR", "Invalid hero PNG header")
    if len(header) == 24:
        width, height = struct.unpack(">II", header[16:24])
        check(0 < width <= 4096 and 0 < height <= 4096, "Invalid hero PNG dimensions")
    else:
        errors.append("Truncated hero PNG header")
except OSError as exc:
    errors.append(f"Missing hero PNG: {exc}")
try:
    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    check(len(cases) == 5 * len(EXPECTED) and len({c["id"] for c in cases}) == 5 * len(EXPECTED), "Expected five unique case definitions per skill")
    for n in EXPECTED:
        check(sum(c["skill"] == n for c in cases) == 5, f"Expected five cases for {n}")
    check(all(
        c["skill"] in EXPECTED
        and isinstance(c["prompt"], str) and c["prompt"].strip()
        and isinstance(c["expected_behavior"], str) and c["expected_behavior"].strip()
        and c["status"] == "not_run"
        and ("setup" not in c or isinstance(c["setup"], str) and c["setup"].strip())
        for c in cases
    ), "Invalid case fields or unsupported execution claim")
except (OSError, ValueError, KeyError, TypeError) as exc:
    errors.append(f"Invalid cases: {exc}")
if errors:
    print("FAIL\n" + "\n".join(f"- {e}" for e in errors))
    sys.exit(1)
print("PASS: eight skills, supporting references, local Markdown links, SVG, PNG header and 40 case definitions.")
print("Host installation and behavior are outside this structural check; see evals/README.md.")
