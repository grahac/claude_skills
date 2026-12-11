#!/usr/bin/env python3
"""Fail when a local path in the plugin marketplace manifest does not exist.

`claude plugin validate` accepts a missing local `source`, so a broken entry
only shows up when someone tries to install it.

Usage:
  script/check-marketplace.py                      # check .claude-plugin/marketplace.json
  script/check-marketplace.py path/to/manifest.json
"""

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
manifest = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO_ROOT / ".claude-plugin/marketplace.json"
errors = []

for plugin in json.loads(manifest.read_text())["plugins"]:
    source = plugin["source"]
    if not isinstance(source, str):
        continue  # remote source (github, url), nothing local to check
    source_dir = REPO_ROOT / source
    if not source_dir.is_dir():
        errors.append(f"{plugin['name']}: source {source} does not exist")
        continue
    for skill in plugin.get("skills", []):
        if not (source_dir / skill / "SKILL.md").is_file():
            errors.append(f"{plugin['name']}: skill {skill} has no SKILL.md")

for error in errors:
    print(f"FAIL  {error}")
if errors:
    sys.exit(1)
print(f"OK    all local paths in {manifest.name} exist")
