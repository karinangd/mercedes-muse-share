#!/usr/bin/env python3
"""Check the pack. Prints FAIL lines and exits 1 when something is broken."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["name", "title", "description", "category", "include_in_prompt"]
# Muse's own skill template asks for these two closing bullets word for word.
CLOSING = (
    "- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.\n\n"
    "- If nothing here fits, look on the web for a maintained API or MCP server and set it up with "
    "[Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.\n"
)
SECRETS = re.compile(
    r"(?i:[\w.+-]+@[\w-]+\.[a-z]{2,})|gh[pousr]_\w{20,}|github_pat_\w{20,}|sk-[\w-]{20,}|AKIA[0-9A-Z]{16}|[A-Z]:[\\/]"
)
# SOUL.md is loaded into every conversation, so growth there is paid every time.
SOUL_BUDGET = 8000

fails = []


def fail(path, why):
    fails.append(f"FAIL {path.relative_to(ROOT).as_posix()}: {why}")


def check_skill(folder):
    meta, body = folder / "skill.yaml", folder / "SKILL.md"
    if not meta.is_file() or not body.is_file():
        fail(folder, "needs SKILL.md and skill.yaml")
        return
    fields = dict(re.findall(r"^(\w+): *(.*)$", meta.read_text("utf-8"), re.M))
    if list(fields) != FIELDS or len(meta.read_text("utf-8").splitlines()) != len(FIELDS):
        fail(meta, f"fields must be {FIELDS}")
    if any(not re.fullmatch(r'"[^"\\]+"', fields.get(f, "")) for f in FIELDS[:4]):
        fail(meta, "text fields must be plain double-quoted strings")
    if fields.get("include_in_prompt") not in ("true", "false"):
        fail(meta, "include_in_prompt must be true or false")
    if fields.get("name") != f'"{folder.name}"':
        fail(meta, "name must match the folder")
    text = body.read_text("utf-8")
    if len(re.findall(r"^# ", text, re.M)) != 1 or not text.startswith("# "):
        fail(body, "must start with its only # title, without frontmatter")
    if re.search(r"^\|", text, re.M) or ";" in text:
        fail(body, "tables and semicolons are not allowed in a skill")
    if not text.endswith(CLOSING):
        fail(body, "must end with the two closing bullets")
    for name in re.findall(r"~/workspace/custom-skills/([\w./-]+)", text):
        if not (ROOT / "custom-skills" / name).is_file():
            fail(body, f"points at a missing file: {name}")


skills = sorted(p for p in (ROOT / "custom-skills").iterdir() if p.is_dir())
for skill in skills:
    check_skill(skill)

listed = subprocess.run(
    ["git", "-C", str(ROOT), "ls-files", "-coz", "--exclude-standard"], capture_output=True, encoding="utf-8"
)
files = [ROOT / f for f in listed.stdout.split("\0") if f] or [p for p in ROOT.rglob("*") if ".git" not in p.parts]
for path in files:
    if SECRETS.search(path.relative_to(ROOT).as_posix()):
        fail(path, "private value in the file name")
    if path.suffix == ".png" or not path.is_file():
        continue
    text = path.read_text("utf-8")
    if path != Path(__file__).resolve() and (hit := SECRETS.search(text)):
        fail(path, f"private value or local path: {hit.group()[:6]}...")
    history = path.name == "CHANGELOG.md" or path.parent.name == "records"
    if path.suffix != ".py" and not history and re.search("[\u2014\u00b7\ufffd]", text):
        fail(path, "em dash, middle dot or broken character")

version = (ROOT / "VERSION").read_text("utf-8").strip()
for name in ("README.md", "CHANGELOG.md", "rules/always-on.md", "rules/agents-section.md"):
    if version not in (ROOT / name).read_text("utf-8"):
        fail(ROOT / name, f"does not name version {version}")

soul = len((ROOT / "rules/always-on.md").read_bytes())
if soul > SOUL_BUDGET:
    fail(ROOT / "rules/always-on.md", f"{soul} bytes, budget {SOUL_BUDGET}")

print("\n".join(fails) or f"PASS skills={len(skills)} soul_bytes={soul} version={version}")
sys.exit(bool(fails))
