#!/usr/bin/env python3
"""Install the pack into a Muse home folder.

The first run needs --name, --relationship and --tone. They are kept in
~/workspace/mercedes-import/profile.json, so an update does not ask again.

python3 scripts/install.py --dry-run   show what would change
python3 scripts/install.py             back up, then install
"""
import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = {"assistant_name": "--name", "relationship": "--relationship", "tone": "--tone"}


def replace_section(old, new, prefix):
    """Replace the `## prefix...` section up to its end marker or the next heading, or append it."""
    head, end = rf"^## {re.escape(prefix)}(?= \(|\n|\Z)", rf"<!-- {re.escape(prefix)} 끝 -->\n?"
    pattern = re.compile(rf"{head}(?:(?!^#{{1,2}} ).)*?{end}|{head}.*?(?=^#{{1,2}} |\Z)", re.M | re.S)
    found = pattern.findall(old)
    if len(found) > 1:
        sys.exit(f"STOP: {len(found)} sections start with '## {prefix}'. Nothing was changed.")
    new = new.strip() + "\n"
    if not found:
        return old.rstrip() + "\n\n" + new
    match = pattern.search(old)
    rest = old[match.end():].lstrip("\n")
    return old[: match.start()] + new + ("\n" + rest if rest else "")


def add_records(old, new):
    """Append the pack's record entries that the live file does not have yet."""
    entries = re.split(r"\n\n(?=- )", new.split("## 기록\n", 1)[1].strip())
    # Match by title line, because Muse may have reworded the body of a live entry.
    titles = [re.search(r"^- (?:이름|시도한 일): .+$", e, re.M).group() for e in entries]
    missing = [e for e, title in zip(entries, titles) if title not in old]
    return old.rstrip() + "\n\n" + "\n\n".join(missing) + "\n" if missing else old


parser = argparse.ArgumentParser()
parser.add_argument("--home", type=Path, default=Path.home())
parser.add_argument("--dry-run", action="store_true")
for field, flag in FIELDS.items():
    parser.add_argument(flag, dest=field)
args = parser.parse_args()
home = args.home

if subprocess.run([sys.executable, str(ROOT / "scripts/check.py")]).returncode:
    sys.exit("STOP: check.py failed. Nothing was changed.")

profile_path = home / "workspace/mercedes-import/profile.json"
profile = json.loads(profile_path.read_text("utf-8")) if profile_path.is_file() else {}
profile.update({field: getattr(args, field).strip() for field in FIELDS if getattr(args, field)})
missing = [flag for field, flag in FIELDS.items() if not profile.get(field)]
if missing:
    sys.exit(f"STOP: ask the user and pass {', '.join(missing)}. Nothing was changed.")
if any(re.search(r"[\n#<>{}()]", profile[field]) for field in FIELDS):
    sys.exit("STOP: the values must be one line without # < > { } ( ). Nothing was changed.")


def filled(source):
    text = (ROOT / source).read_text("utf-8")
    for field in FIELDS:
        text = text.replace("{" + field + "}", profile[field])
    return text


soul, agents = home / "SOUL.md", home / "AGENTS.md"
for path in (soul, agents):
    if not path.is_file():
        sys.exit(f"STOP: {path} not found. Nothing was changed.")

# A new name replaces the section installed under the old name instead of adding a second one.
installed = re.findall(r"^## (.+ 지침) \((?:mercedes|pack) [\d.]+[^)\n]*\)$", soul.read_text("utf-8"), re.M)
if len(installed) > 1:
    sys.exit(f"STOP: SOUL.md has {len(installed)} pack sections: {', '.join(installed)}. Ask the user which to remove.")
section = installed[0] if installed else f"{profile['assistant_name']} 지침"

if not installed and re.search(rf"^## {re.escape(section)}(?= \(|$)", soul.read_text("utf-8"), re.M):
    sys.exit(f"STOP: SOUL.md already has a '## {section}' section that is not from this pack. Ask the user to rename it.")

plan = {profile_path: (json.dumps(profile, ensure_ascii=False, indent=2) + "\n").encode()}
for path, source, prefix in (
    (soul, "rules/always-on.md", section),
    (agents, "rules/agents-section.md", "Mercedes import"),
):
    plan[path] = replace_section(path.read_text("utf-8"), filled(source), prefix).encode()
for name in ("IMPOSSIBLE.md", "DECISIONS.md"):
    path, new = home / "workspace/mercedes-import" / name, (ROOT / "records" / name).read_text("utf-8")
    plan[path] = (add_records(path.read_text("utf-8"), new) if path.is_file() else new).encode()
for source in (ROOT / "custom-skills").rglob("*"):
    if not source.is_file():
        continue
    target = home / "workspace/custom-skills" / source.relative_to(ROOT / "custom-skills")
    meta = target.parent / "skill.yaml"
    if meta.is_file() and "skill_improvement" in meta.read_text("utf-8"):
        sys.exit(f"STOP: {meta.parent} belongs to the self-improvement review. Nothing was changed.")
    plan[target] = source.read_bytes()

plan = {p: data for p, data in plan.items() if not p.is_file() or p.read_bytes() != data}
for path in plan:
    print("UPDATE" if path.is_file() else "ADD", path)
    if path in (soul, agents):
        lines = difflib.ndiff(path.read_text("utf-8").splitlines(), plan[path].decode().splitlines())
        print("\n".join(f"  REMOVE {line[2:]}" for line in lines if line.startswith("- ") and line[2:].strip()))
if args.dry_run or not plan:
    print(f"{len(plan)} files would change" if plan else "Already up to date")
    sys.exit()

backup = home / "workspace/mercedes-import/backup" / datetime.now().strftime("%Y%m%d-%H%M%S")
for path in plan:
    if path.is_file():
        copy = backup / path.relative_to(home)
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, copy)
staged = []
for path, data in plan.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        path.write_bytes(data)
    except PermissionError:
        # Muse blocks shell writes to SOUL.md and AGENTS.md: only its file edit tool may change them.
        copy = home / "workspace/mercedes-import/staged" / path.relative_to(home)
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_bytes(data)
        staged.append((path, copy))
blocked = [path for path, _ in staged]
bad = [str(p) for p, data in plan.items() if p not in blocked and p.read_bytes() != data]
print(f"BACKUP {backup}")
print(f"FAIL {bad}" if bad else f"INSTALLED {len(plan) - len(staged)} files")
for path, copy in staged:
    print(f"EDIT {path}: make it identical to {copy} with the file edit tool, then run install.py again")
sys.exit(bool(bad or staged))
