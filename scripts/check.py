#!/usr/bin/env python3
"""Check every package in packages/ the way the portal will read it.

Each package is a folder in Thunderstore format:
  packages/<Name>/manifest.json   name, version_number, website_url, description, dependencies
  packages/<Name>/icon.png        256 x 256 PNG
  packages/<Name>/README.md
  anything else (plugins/, config/, ...) goes into the zip as it is.

  python3 scripts/check.py            check all packages
  python3 scripts/check.py --list     also print "<Name> <version>" per package
"""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "packages"
NAME = re.compile(r"[A-Za-z0-9_]{1,64}")
VERSION = re.compile(r"\d{1,5}\.\d{1,5}\.\d{1,5}")
DEPENDENCY = re.compile(r"[A-Za-z0-9_]{1,64}-[A-Za-z0-9_]{1,64}-\d{1,5}\.\d{1,5}\.\d{1,5}")
KEYS = {"name", "version_number", "website_url", "description", "dependencies"}
MAX_DESCRIPTION = 250
MAX_DEPENDENCIES = 60
MAX_ZIP_MB = 200
PNG = b"\x89PNG\r\n\x1a\n"


def check(folder: Path) -> tuple[str, str, list[str]]:
    errors: list[str] = []
    try:
        m = json.loads((folder / "manifest.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        return folder.name, "", [f"manifest.json: {e}"]
    if not isinstance(m, dict) or set(m) != KEYS:
        errors.append(f"manifest.json: needs exactly {sorted(KEYS)}")
        m = m if isinstance(m, dict) else {}
    name, version = m.get("name"), m.get("version_number")
    if not (isinstance(name, str) and NAME.fullmatch(name)):
        errors.append("name: letters, digits and _ only")
    elif name != folder.name:
        errors.append(f"name '{name}' must match the folder name '{folder.name}'")
    if not (isinstance(version, str) and VERSION.fullmatch(version)):
        errors.append("version_number: like 1.0.0")
    url = m.get("website_url")
    if not (isinstance(url, str) and (url == "" or url.startswith("https://"))):
        errors.append("website_url: empty or https://...")
    desc = m.get("description")
    if not (isinstance(desc, str) and 0 < len(desc) <= MAX_DESCRIPTION):
        errors.append(f"description: 1 to {MAX_DESCRIPTION} characters")
    deps = m.get("dependencies")
    if not (isinstance(deps, list) and len(deps) <= MAX_DEPENDENCIES
            and all(isinstance(d, str) and DEPENDENCY.fullmatch(d) for d in deps)):
        errors.append("dependencies: a list like ['denikson-BepInExPack_Valheim-5.4.2333']")
    elif len({d.rsplit("-", 1)[0] for d in deps}) != len(deps):
        errors.append("dependencies: the same mod is listed twice")
    try:
        head = (folder / "icon.png").read_bytes()[:24]
        if head[:8] != PNG or struct.unpack(">II", head[16:24]) != (256, 256):
            errors.append("icon.png: must be a 256 x 256 PNG")
    except OSError:
        errors.append("icon.png: missing")
    if not (folder / "README.md").is_file():
        errors.append("README.md: missing")
    size = 0
    for p in folder.rglob("*"):
        if p.is_symlink():
            errors.append(f"{p.relative_to(folder)}: links aren't allowed")
        elif p.is_file():
            size += p.stat().st_size
    if size > MAX_ZIP_MB * 1_000_000:
        errors.append(f"package is over {MAX_ZIP_MB} MB")
    return folder.name, version if isinstance(version, str) else "", errors


def main() -> int:
    folders = sorted(p for p in ROOT.iterdir() if p.is_dir()) if ROOT.is_dir() else []
    bad = 0
    for folder in folders:
        name, version, errors = check(folder)
        for e in errors:
            print(f"{folder.name}: {e}", file=sys.stderr)
        bad += bool(errors)
        if not errors and "--list" in sys.argv:
            print(name, version)
    if bad:
        print(f"{bad} package(s) need fixing", file=sys.stderr)
        return 1
    if "--list" not in sys.argv:
        print(f"{len(folders)} package(s) OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
