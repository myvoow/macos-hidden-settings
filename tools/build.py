#!/usr/bin/env python3
"""Rebuilds list.txt from data.json. Run it after every change in data.json."""
import json, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, "data.json"), encoding="utf-8"))
s, macos, music, apps = data["source"], data["macos"], data["music"], data["apps"]
flags = sum(len(d["flags"]) for d in macos)
out = [
    "# macOS and Apple Music hidden settings",
    f"# macOS {s['macos']} ({s['build']}), Music {s['music']}, {s['mac']}, {s['date']}",
    f"# {len(apps)} settings of macOS and its apps, {len(music)} Music settings, {len(macos)} macOS feature flag domains, {flags} flags",
    "# How to use them, what each word means, how to undo: AGENTS.md",
    "",
    "== APPS AND SYSTEM ==",
    "# domain | key | type | default | evidence | effect",
]
section = None
for a in apps:
    if (a["domain"], a["app"]["en"]) != section:
        section = (a["domain"], a["app"]["en"])
        out.append(f"\n# {a['app']['en']}")
    out.append(f"{a['domain']} | {a['key']} | {a['type']} | {a['default']} | {a['evidence']} | {a['en']}")
out += [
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
print(len(apps), "app and system settings,", len(music), "Music settings,", len(macos), "domains,", flags, "flags")
