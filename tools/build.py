#!/usr/bin/env python3
"""Rebuilds list.txt and keys.txt from data.json. Run it after every change in data.json."""
import json, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, "data.json"), encoding="utf-8"))
s, macos, music, apps = data["source"], data["macos"], data["music"], data["apps"]
env, kernel, jsc, config = data["env"], data["kernel"], data["jsc"], data["config"]
flags = sum(len(d["flags"]) for d in macos)
total = len(apps) + len(env) + len(kernel) + len(jsc) + len(config) + len(music)
out = [
    "# macOS and Apple Music hidden settings",
    f"# macOS {s['macos']} ({s['build']}), Music {s['music']}, {s['mac']}, {s['date']}",
    f"# {total} explained settings: {len(apps)} of macOS and its apps, {len(env)} environment variables, "
    f"{len(kernel)} kernel values, {len(jsc)} JavaScript options, {len(config)} options of commands and system files, "
    f"{len(music)} Music settings",
    f"# {len(macos)} macOS feature flag domains, {flags} flags",
    "# How to use them, what each word means, how to undo: AGENTS.md",
]


def table(title, columns, rows, line, group):
    """Adds one section, with a '# name' line each time the group changes."""
    out.extend(["", f"== {title} ==", f"# {columns}"])
    last = None
    for r in rows:
        if group(r) != last:
            last = group(r)
            out.append(f"\n# {r['app']['en']}")
        out.append(line(r))


table("APPS AND SYSTEM", "domain | key | type | default | evidence | effect", apps,
      lambda a: f"{a['domain']} | {a['key']} | {a['type']} | {a['default']} | {a['evidence']} | {a['en']}",
      lambda a: (a["domain"], a["app"]["en"]))
table("ENVIRONMENT VARIABLES", "name | program | evidence | effect", env,
      lambda e: f"{e['name']} | {e['program']} | {e['evidence']} | {e['en']}", lambda e: e["app"]["en"])
table("KERNEL", "name | value on the test Mac | evidence | effect", kernel,
      lambda k: f"{k['name']} | {k['value']} | {k['evidence']} | {k['en']}", lambda k: k["app"]["en"])
table("JAVASCRIPT", "name | default | evidence | effect", jsc,
      lambda j: f"{j['name']} | {j['default']} | {j['evidence']} | {j['en']}", lambda j: j["app"]["en"])
table("COMMANDS AND FILES", "command or file | name | value | evidence | effect", config,
      lambda c: f"{c['where']} | {c['name']} | {c['value']} | {c['evidence']} | {c['en']}", lambda c: c["where"])
out += [
    "",
    "== MUSIC ==",
    "# key | type | default | evidence | effect",
]
out += [f"{m['key']} | {m['type']} | {m['default']} | {m['evidence']} | {m['en']}" for m in music]
out += ["", "== RELATED ==", "# where | key | value | effect"]
out += [f"{r['where']} | {r['key']} | {r['value']} | {r['en']}" for r in data["related"]]
out += ["", "== MACOS ==", "# [domain] name | certainty | description, then one domain/flag and its state per line, with a guess of what it does when the name is clear"]
for d in macos:
    out.append(f"\n[{d['domain']}] {d['name']['en']} | {d['certainty']} | {d['description']['en']}")
    about = d.get("about", {})
    out += [f"{d['domain']}/{f} {state}" + (f" | {about[f]['en']}" if f in about else "") for f, state in d["flags"].items()] or ["(empty)"]
open(os.path.join(root, "list.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
keys = [
    f"# Names found in the code of macOS {s['macos']} ({s['build']}, Intel) that look like settings and are not. Changing them is useless or risky",
    "# domain | program | name | type | default | kind | what it is",
    "# kind: memory = the program writes it down for itself, server = sent by Apple's servers,",
    "#       field = part of a file, message or layout, fragment = cut text found by the scanner",
    "",
] + [f"{o['domain']} | {o['program']} | {o['key']} | {o['type']} | {o['default']} | {o['kind']} | {o['en']}" for o in data["others"]]
open(os.path.join(root, "keys.txt"), "w", encoding="utf-8").write("\n".join(keys) + "\n")
print(total, "explained settings,", len(apps), "of apps and system,", len(macos), "domains,", flags, "flags")
