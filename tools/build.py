#!/usr/bin/env python3
"""Rebuilds list.txt from data.json. Run it after every change in data.json."""
import json, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, "data.json"), encoding="utf-8"))
s, macos, music = data["source"], data["macos"], data["music"]
flags = sum(len(d["flags"]) for d in macos)
out = [
    "# macOS and Apple Music hidden settings",
    f"# macOS {s['macos']} ({s['build']}), Music {s['music']}, {s['mac']}, {s['date']}",
    f"# {len(music)} Music settings, {len(macos)} macOS feature flag domains, {flags} flags",
    "# How to use them, what each word means, how to undo: AGENTS.md",
    "",
    "== MUSIC ==",
    "# key | type | default | evidence | effect",
]
out += [f"{m['key']} | {m['type']} | {m['default']} | {m['evidence']} | {m['en']}" for m in music]
out += ["", "== RELATED ==", "# where | key | value | effect"]
out += [f"{r['where']} | {r['key']} | {r['value']} | {r['en']}" for r in data["related"]]
out += ["", "== MACOS ==", "# [domain] name | certainty | description, then one domain/flag and its state per line"]
for d in macos:
    out.append(f"\n[{d['domain']}] {d['name']['en']} | {d['certainty']} | {d['description']['en']}")
    out += [f"{d['domain']}/{f} {state}" for f, state in d["flags"].items()] or ["(empty)"]
open(os.path.join(root, "list.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(music), "Music settings,", len(macos), "domains,", flags, "flags")
