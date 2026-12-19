#!/usr/bin/env python3
"""
sync_plugin_skills.py — keep Claude Code + Cursor skill discovery in sync with
bundled catalog skills.

Claude Code's plugin only auto-loads paths listed in `.claude-plugin/marketplace.json`
(and `.claude-plugin/plugin.json`). Nested `skills/<domain>/<id>/SKILL.md` trees are
invisible unless each path is registered. Cursor loads `.cursor/skills/<id>/SKILL.md`.

  python tools/sync_plugin_skills.py --write   # regenerate plugin + Cursor pointers
  python tools/sync_plugin_skills.py --check   # CI gate: fail if those files drifted

Requires pyyaml.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
import textwrap

try:
    import yaml
except ImportError:
    print("pyyaml required: pip install pyyaml")
    sys.exit(2)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "catalog")
MARKETPLACE = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
PLUGIN = os.path.join(ROOT, ".claude-plugin", "plugin.json")
CURSOR_SKILLS = os.path.join(ROOT, ".cursor", "skills")
BRAIN_SKILL = os.path.join(ROOT, "brain", "SKILL.md")

PLUGIN_NAME = "auto-reverse"
PLUGIN_DESCRIPTION = (
    "A collection of fully automated reverse-engineering skills "
    "(Android / Web / Windows) — feed the AI a single target and it reverses it "
    "end to end. Includes an analysis-brain orchestrator + domain skill libraries "
    "+ a tool registry."
)
PLUGIN_VERSION = "0.1.0"


def load_bundled_skills() -> list[dict]:
    """Catalog entries with type=skill and bundled=true, in (domain, id) order."""
    found = []
    for path in sorted(glob.glob(os.path.join(CATALOG, "*.yaml"))):
        if os.path.basename(path) == "targets.yaml":
            continue
        with open(path, encoding="utf-8") as fh:
            doc = yaml.safe_load(fh) or {}
        for entry in doc.get("entries", []):
            if entry.get("type") != "skill" or entry.get("bundled") is not True:
                continue
            skill_id = entry["id"]
            domain = entry["domain"]
            if domain == "framework":
                rel = os.path.join("skills", "frameworks", skill_id)
            else:
                rel = os.path.join("skills", domain, skill_id)
            rel = rel.replace("\\", "/")
            abs_dir = os.path.join(ROOT, *rel.split("/"))
            skill_md = os.path.join(abs_dir, "SKILL.md")
            found.append({
                "id": skill_id,
                "domain": domain,
                "name": entry.get("name", skill_id),
                "capability": entry.get("capability", ""),
                "rel": rel,
                "skill_md": skill_md,
            })
    found.sort(key=lambda e: (e["domain"], e["id"]))
    return found


def parse_frontmatter(path: str) -> tuple[str, str]:
    """Return (name, description) from a SKILL.md YAML frontmatter block.

    Many existing skills keep an unquoted `description:` with colons inside the
    sentence, which is not valid YAML — fall back to a line parse in that case.
    """
    default_name = os.path.basename(os.path.dirname(path))
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if not text.startswith("---"):
        return default_name, ""
    end = text.find("\n---", 3)
    if end < 0:
        return default_name, ""
    block = text[4:end]
    try:
        meta = yaml.safe_load(block) or {}
        if isinstance(meta, dict):
            return str(meta.get("name") or default_name), str(meta.get("description") or "")
    except yaml.YAMLError:
        pass
    name_m = re.search(r"(?m)^name:\s*(.+?)\s*$", block)
    desc_m = re.search(r"(?ms)^description:\s*(.+)\s*$", block)
    name = name_m.group(1).strip() if name_m else default_name
    desc = desc_m.group(1).strip() if desc_m else ""
    return name, desc


def plugin_skill_paths(bundled: list[dict]) -> list[str]:
    return ["brain"] + [e["rel"] for e in bundled]


def expected_marketplace(bundled: list[dict]) -> dict:
    return {
        "name": PLUGIN_NAME,
        "description": PLUGIN_DESCRIPTION,
        "version": PLUGIN_VERSION,
        "plugins": [
            {
                "name": PLUGIN_NAME,
                "source": "./",
                "description": (
                    "auto-reverse-orchestrator brain + all bundled domain skills"
                ),
                "skills": plugin_skill_paths(bundled),
            }
        ],
    }


def expected_plugin(bundled: list[dict]) -> dict:
    return {
        "name": PLUGIN_NAME,
        "description": PLUGIN_DESCRIPTION,
        "version": PLUGIN_VERSION,
        "skills": plugin_skill_paths(bundled),
    }


def _pointer_markdown(name: str, description: str, body: str) -> str:
    desc = " ".join((description or name).split())
    front = yaml.safe_dump(
        {"name": name, "description": desc},
        sort_keys=False,
        allow_unicode=True,
        width=10000,
    ).strip()
    return f"---\n{front}\n---\n\n{body.rstrip()}\n"


def cursor_pointer_body(entry: dict, name: str, description: str) -> str:
    rel = entry["rel"]
    desc = description.strip() or str(entry.get("capability") or name)
    body = textwrap.dedent(f"""\
    # {name}

    This is a Cursor discovery pointer. **Read and follow the canonical skill
    before doing any work:**

    `{rel}/SKILL.md`

    Scripts, references, and helper files live next to that file. Resolve every
    relative path from `{rel}/`, not from `.cursor/skills/`.

    Catalog routing: domain `{entry["domain"]}`, id `{entry["id"]}`.
    """)
    return _pointer_markdown(name, desc, body)


def brain_pointer_body() -> str:
    name, description = parse_frontmatter(BRAIN_SKILL)
    body = textwrap.dedent(f"""\
    # {name}

    This is a Cursor discovery pointer. **Read and follow the canonical orchestrator
    skill before doing any work:**

    `brain/SKILL.md`

    Playbooks, artifact schemas, and the decision tree live under `brain/`.
    Resolve every relative path from `brain/`, not from `.cursor/skills/`.
    """)
    return _pointer_markdown(name, description or name, body)


def expected_cursor_files(bundled: list[dict]) -> dict[str, str]:
    files = {
        os.path.join(CURSOR_SKILLS, "auto-reverse-orchestrator", "SKILL.md"): (
            brain_pointer_body()
        )
    }
    for entry in bundled:
        name, description = parse_frontmatter(entry["skill_md"])
        path = os.path.join(CURSOR_SKILLS, entry["id"], "SKILL.md")
        files[path] = cursor_pointer_body(entry, name, description)
    return files


def dump_json(data: dict) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def read_json(path: str) -> dict | None:
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def validate_bundled(bundled: list[dict]) -> list[str]:
    errors = []
    if not os.path.isfile(BRAIN_SKILL):
        errors.append(f"missing {os.path.relpath(BRAIN_SKILL, ROOT)}")
    for entry in bundled:
        if not os.path.isfile(entry["skill_md"]):
            errors.append(
                f"catalog bundled skill {entry['id']} has no {entry['rel']}/SKILL.md"
            )
    return errors


def write_all(bundled: list[dict]) -> None:
    os.makedirs(os.path.dirname(MARKETPLACE), exist_ok=True)
    with open(MARKETPLACE, "w", encoding="utf-8") as fh:
        fh.write(dump_json(expected_marketplace(bundled)))
    with open(PLUGIN, "w", encoding="utf-8") as fh:
        fh.write(dump_json(expected_plugin(bundled)))
    for path, body in expected_cursor_files(bundled).items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(body)


def check_all(bundled: list[dict]) -> list[str]:
    errors = validate_bundled(bundled)
    want_m = expected_marketplace(bundled)
    got_m = read_json(MARKETPLACE)
    if got_m != want_m:
        errors.append(
            ".claude-plugin/marketplace.json is out of sync with bundled skills. "
            "Run: python tools/sync_plugin_skills.py --write"
        )
    want_p = expected_plugin(bundled)
    got_p = read_json(PLUGIN)
    if got_p != want_p:
        errors.append(
            ".claude-plugin/plugin.json is out of sync with bundled skills. "
            "Run: python tools/sync_plugin_skills.py --write"
        )
    expected_files = expected_cursor_files(bundled)
    for path, body in expected_files.items():
        rel = os.path.relpath(path, ROOT)
        if not os.path.isfile(path):
            errors.append(f"missing {rel}")
            continue
        with open(path, encoding="utf-8") as fh:
            if fh.read() != body:
                errors.append(f"{rel} drifted from catalog/frontmatter")
    if os.path.isdir(CURSOR_SKILLS):
        actual = set()
        for dirpath, _dirnames, filenames in os.walk(CURSOR_SKILLS):
            for name in filenames:
                if name == "SKILL.md":
                    actual.add(os.path.join(dirpath, name))
        extra = actual - set(expected_files)
        for path in sorted(extra):
            errors.append(f"unexpected Cursor skill {os.path.relpath(path, ROOT)}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="regenerate plugin + Cursor pointers")
    mode.add_argument("--check", action="store_true", help="fail if generated files drifted (default)")
    args = parser.parse_args(argv)

    bundled = load_bundled_skills()
    missing = validate_bundled(bundled)
    if missing:
        print("\n".join(missing))
        return 1

    if args.write:
        write_all(bundled)
        print(
            f"wrote plugin skill list ({1 + len(bundled)} entries: brain + "
            f"{len(bundled)} bundled) and Cursor pointers"
        )
        return 0

    errors = check_all(bundled)
    if errors:
        print(f"sync_plugin_skills: {len(errors)} error(s)")
        print("\n".join("  ✗ " + e for e in errors))
        return 1
    print(
        f"sync_plugin_skills: ok — brain + {len(bundled)} bundled skills registered"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
