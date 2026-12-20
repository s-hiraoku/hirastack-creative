"""Check that the plugin manifest names every skill and that the marketplace lists exactly this plugin."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
problems = []
on_disk = sorted(f"./skills/{p.name}" for p in (root / "skills").iterdir() if p.is_dir())
if sorted(plugin.get("skills", [])) != on_disk:
    problems.append(f"plugin.json skills {sorted(plugin.get('skills', []))} != skills/ folders {on_disk}")
if [p.get("name") for p in market.get("plugins", [])] != [plugin.get("name")]:
    problems.append("marketplace.json must list exactly the plugin named in plugin.json")
if not re.fullmatch(r"\d+\.\d+\.\d+", str(plugin.get("version", ""))):
    problems.append("plugin.json version must look like x.y.z")
for problem in problems:
    print(problem, file=sys.stderr)
sys.exit(1 if problems else 0)
