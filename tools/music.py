#!/usr/bin/env python3
"""Prints the hidden settings that Music reads: name, type and default value.

    python3 tools/music.py [path to the Music executable]

Works on the Intel half of the app, which every copy of Music for macOS 26 contains, so it also
runs on Apple silicon Macs. No address is hard-coded: the two reading functions are found through
two known names, "noHLS" (on/off) and "content_view_timeout" (number).
"""
import struct, sys

path = sys.argv[1] if len(sys.argv) > 1 else "/System/Applications/Music.app/Contents/MacOS/Music"
data = open(path, "rb").read()

# Keep the x86_64 slice only.
if data[:4] == b"\xca\xfe\xba\xbe":
    for i in range(struct.unpack_from(">I", data, 4)[0]):
        cpu, _, offset, size, _ = struct.unpack_from(">5I", data, 8 + 20 * i)
        if cpu == 0x01000007:
            data = data[offset:offset + size]
            break
    else:
        sys.exit("no Intel code in this file")

sections, pos = [], 32
for _ in range(struct.unpack_from("<I", data, 16)[0]):
    cmd, size = struct.unpack_from("<II", data, pos)
    if cmd == 0x19:
        for i in range(struct.unpack_from("<I", data, pos + 64)[0]):
            p = pos + 72 + 80 * i
            sections.append((data[p:p + 16].rstrip(b"\0"), *struct.unpack_from("<QQI", data, p + 32)))
    pos += size
_, base, size, offset = next(s for s in sections if s[0] == b"__text")
text = data[offset:offset + size]


def string(address):
    """The C string at this address, or None."""
    for name, start, length, off in sections:
        if name == b"__cstring" and start <= address < start + length:
            p = off + address - start
            return data[p:data.find(b"\0", p)].decode("utf-8", "replace")


def calls():
    """Every direct call or tail jump: (position, target address)."""
    for op in (b"\xe8", b"\xe9"):
        i = text.find(op)
        while 0 <= i <= len(text) - 5:
            yield i, base + i + 5 + struct.unpack_from("<i", text, i + 1)[0]
            i = text.find(op, i + 1)


def argument(i):
    """The string loaded in rdi (lea rdi, [rip+x]) shortly before position i."""
    for k in range(7, 60):
        if text[i - k:i - k + 3] == b"\x48\x8d\x3d":
            return string(base + i - k + 7 + struct.unpack_from("<i", text, i - k + 3)[0])


def default(i):
    """The default value loaded in esi before position i, or '?' when Music computes it."""
    for k in range(2, 48):
        code = text[i - k:i - k + 5]
        if code[:2] == b"\x31\xf6":
            return 0
        if code[:1] == b"\xbe" and code[3:5] in (b"\0\0", b"\xff\xff"):
            return struct.unpack_from("<i", code, 1)[0]
        if code[:1] == b"\x6a" and code[2:3] == b"\x5e":
            return code[1]
        if code[:1] == b"\x89" and code[1] & 0xC7 == 0xC6 or code[:1] == b"\x8b" and code[1] & 0x38 == 0x30:
            return "?"   # mov from another register or from memory
        if code[:1] == b"\x0f" and (code[1] == 0xB6 or code[1] >> 4 == 4) and code[2] & 0x38 == 0x30:
            return "?"   # movzx, cmov
    return "?"


found = {}
for i, target in calls():
    name = argument(i)
    if name:
        found.setdefault(target, {}).setdefault(name, default(i))
switches = next(v for v in found.values() if "noHLS" in v)
numbers = next(v for v in found.values() if "content_view_timeout" in v)
for kind, names in (("bool", switches), ("int", numbers)):
    for name, value in sorted(names.items()):
        if not name.startswith("0123"):
            print(name, kind, value)
