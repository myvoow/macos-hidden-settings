#!/usr/bin/env python3
"""Finds the preferences that Apple programs read, straight from their Intel code.

    python3 tools/prefs.py /System/Library/CoreServices/Dock.app/Contents/MacOS/Dock
    python3 tools/prefs.py --system AppKit        # a framework of the running Intel Mac

Prints: key | type | domain | read, written or both. "-" as domain means the program's own domain.

Nothing is run or changed. The script follows the registers that carry a key up to each call of
NSUserDefaults or CFPreferences, and through the small helper functions many programs put around
them. It misses keys that are built while running, and most SwiftUI ones.
"""
import bisect, ctypes, mmap, re, struct, sys

READ = {"boolForKey:": "bool", "integerForKey:": "int", "floatForKey:": "float", "doubleForKey:": "float",
        "stringForKey:": "string", "arrayForKey:": "array", "stringArrayForKey:": "array",
        "dictionaryForKey:": "dict", "dataForKey:": "data", "URLForKey:": "url",
        "objectForKey:": "any", "valueForKey:": "any"}
UNSURE = {"objectForKey:", "valueForKey:", "setObject:forKey:", "setValue:forKey:"}   # dictionaries use them as well
WRITE = {"setBool:forKey:", "setInteger:forKey:", "setFloat:forKey:", "setDouble:forKey:", "setObject:forKey:",
         "setURL:forKey:", "setValue:forKey:"}
RAX, RCX, RDX, RSI, RDI = 0, 1, 2, 6, 7
# name: (type, register of the key, register of the domain)
CF = {"_CFPreferencesCopyAppValue": ("any", RDI, RSI), "_CFPreferencesCopyValue": ("any", RDI, RSI),
      "_CFPreferencesGetAppBooleanValue": ("bool", RDI, RSI), "_CFPreferencesGetAppIntegerValue": ("int", RDI, RSI),
      "_CFPreferencesSetAppValue": (None, RDI, RDX), "_CFPreferencesSetValue": (None, RDI, RDX)}
SAME = {"_objc_retain": RDI, "_objc_retainAutoreleasedReturnValue": RDI, "_objc_claimAutoreleasedReturnValue": RDI,
        "_objc_autoreleaseReturnValue": RDI, "_objc_retainAutoreleaseReturnValue": RDI, "_CFRetain": RDI,
        "_CFStringCreateWithCString": RSI, "_CFStringCreateWithCStringNoCopy": RSI}   # functions that return this argument
SWIFT = "_$sSS10FoundationE19_bridgeToObjectiveCSo8NSStringCyF"
STORAGE, KINDS = "_$s7SwiftUI10AppStorageV", {"SbRszl": "bool", "SiRszl": "int", "SdRszl": "float", "SSRszl": "string"}   # @AppStorage
NEXT = {RDI: RSI, RSI: RDX, RDX: RCX, RCX: 8}   # a Swift string takes two registers
CALL = re.compile(rb"([\xe8\xe9]....)|\xff[\x15\x25]....|[\x48\x4c]\x8b[\x05\x0d\x15\x1d\x25\x2d\x35\x3d]....", re.S)
KNOWN = ["_objc_msgSend", SWIFT, *CF, *SAME]
LOST = (0, 1, 2, 6, 7, 8, 9, 10, 11)   # registers a call does not keep

EVENT = re.compile(
    rb"([\x48\x4c][\x8b\x8d][\x05\x0d\x15\x1d\x25\x2d\x35\x3d]....)"   # 1 mov/lea reg, [rip+x]
    rb"|([\x48\x49\x4c\x4d][\x89\x8b][\xc0-\xff])"                      # 2 mov reg, reg
    rb"|([\x48\x49\x4c\x4d]\x8b[\x00-\x3f])"                            # 3 mov reg, [reg]
    rb"|([\x48\x49][\xb8-\xbf].{8})"                                    # 4 mov reg, 64-bit constant
    rb"|([\xe8\xe9]....)"                                               # 5 call or jump
    rb"|(\xff[\x15\x25]....)"                                           # 6 call or jump [rip+x]
    rb"|(\x41?\xff[\xd0-\xd7])"                                        # 7 call reg
    rb"|([\x48\x49\x4c\x4d][\x89\x8b](?:[\x40-\x7f].|[\x80-\xbf]....))"   # 8 mov to or from [reg+x], often the stack
    rb"|([\x48\x49\x4c\x4d]\x8d[\x40-\x7f].)", re.S)                    # 9 lea reg, [reg+x]


class Image:
    """A Mach-O. read(address, size) and pointer(address) work the same for a file and for the shared cache."""

    def __init__(self, header, linkedit, slide=0):
        self.sections, self.symbols, self.starts, text, segments = [], {}, [], 0, {}
        pos = 32
        for _ in range(struct.unpack_from("<I", header, 16)[0]):
            cmd, size = struct.unpack_from("<II", header, pos)
            if cmd == 0x19:
                segment = header[pos + 8:pos + 24].rstrip(b"\0")
                segments[segment] = struct.unpack_from("<4Q", header, pos + 24)
                for i in range(struct.unpack_from("<I", header, pos + 64)[0]):
                    p = pos + 72 + 80 * i
                    start, length, offset = struct.unpack_from("<QQI", header, p + 32)
                    self.sections.append((header[p:p + 16].rstrip(b"\0").decode(), start + slide, length, offset,
                                          *struct.unpack_from("<II", header, p + 68)))
            elif cmd == 0x26:   # function starts
                offset, length = struct.unpack_from("<II", header, pos + 8)
                raw, address, value, shift = linkedit(segments[b"__LINKEDIT"], offset, length), segments[b"__TEXT"][0] + slide, 0, 0
                for byte in raw:
                    value |= (byte & 127) << shift
                    shift += 7
                    if byte < 128:
                        if not value:
                            break
                        address += value
                        self.starts.append(address)
                        value = shift = 0
            pos += size


def from_file(path):
    with open(path, "rb") as f:
        data = mmap.mmap(f.fileno(), 0, prot=mmap.PROT_READ)
    base = 0
    if data[:4] == b"\xca\xfe\xba\xbe":
        for i in range(struct.unpack_from(">I", data, 4)[0]):
            cpu, _, offset, _, _ = struct.unpack_from(">5I", data, 8 + 20 * i)
            if cpu == 0x01000007:
                base = offset
                break
        else:
            return None
    if data[base:base + 8] != b"\xcf\xfa\xed\xfe\x07\0\0\x01":
        return None
    count, length = struct.unpack_from("<II", data, base + 16)
    header = data[base:base + 32 + length]
    image = Image(header, lambda segment, offset, size: data[base + offset:base + offset + size])
    spans = [(start, size, offset) for _, start, size, offset, _, _ in image.sections if offset]
    if not spans:
        return None
    low = min(start for start, _, _ in spans) & ~0xFFFFFFF

    def read(address, size):
        for start, length, offset in spans:
            if start <= address < start + length:
                p = base + offset + address - start
                return data[p:p + min(size, start + length - address)]
        return b""

    def pointer(address):
        raw = read(address, 8)
        if len(raw) < 8:
            return 0
        value = struct.unpack("<Q", raw)[0] & 0xFFFFFFFFF   # chained fixups keep the target in the low bits
        return value if value >= low else value + low

    image.read, image.pointer = read, pointer
    # Imported functions, from the indirect symbol table.
    pos, symtab, dysym = 32, None, None
    for _ in range(count):
        cmd, size = struct.unpack_from("<II", header, pos)
        if cmd == 2:
            symtab = struct.unpack_from("<4I", header, pos + 8)
        elif cmd == 0xB:
            dysym = struct.unpack_from("<2I", header, pos + 56)
        pos += size
    for name, start, size, _, first, width in image.sections if symtab and dysym else ():
        if name in ("__stubs", "__got", "__la_symbol_ptr"):
            step = width if name == "__stubs" else 8
            for i in range(min(size // step, dysym[1] - first)):
                index = struct.unpack_from("<I", data, base + dysym[0] + 4 * (first + i))[0]
                if index < symtab[1]:
                    p = base + symtab[2] + struct.unpack_from("<I", data, base + symtab[0] + 16 * index)[0]
                    image.symbols[start + i * step] = data[p:data.find(b"\0", p)].decode("utf-8", "replace")
    return image


def from_system():
    """Every image of the shared cache that macOS maps in this very process: (path, function that opens it)."""
    lib, size, read = ctypes.CDLL(None), ctypes.c_size_t(), ctypes.string_at
    lib._dyld_get_shared_cache_range.restype = ctypes.c_void_p
    cache = lib._dyld_get_shared_cache_range(ctypes.byref(size))
    slide, end = cache - struct.unpack("<Q", read(cache + struct.unpack("<I", read(cache + 16, 4))[0], 8))[0], cache + size.value
    ctypes.CDLL("/System/Library/Frameworks/Foundation.framework/Foundation")
    foundation, known = ctypes.CDLL("/usr/lib/swift/libswiftFoundation.dylib"), {}
    for name in KNOWN:
        try:
            known[ctypes.cast(getattr(foundation, name[1:]), ctypes.c_void_p).value] = name
        except AttributeError:
            pass

    def pointer(address):
        return struct.unpack("<Q", read(address, 8))[0] if cache <= address < end - 8 else 0

    def load(address):
        header = read(address, 32 + struct.unpack("<I", read(address + 20, 4))[0])
        image = Image(header, lambda s, offset, n: read(s[0] + slide + offset - s[2], n), slide)
        image.read = lambda a, n: read(a, n) if cache <= a < end - n else b""
        image.pointer = pointer
        for name, start, size, _, _, width in image.sections:
            if name in ("__got", "__la_symbol_ptr"):
                for a in range(start, start + size, 8):
                    if pointer(a) in known:
                        image.symbols[a] = known[pointer(a)]
            elif name == "__stubs" and width:
                for a in range(start, start + size, width):
                    code = read(a, 6)
                    target = pointer(a + 6 + struct.unpack("<i", code[2:])[0]) if code[:2] == b"\xff\x25" else 0
                    if target in known:
                        image.symbols[a] = known[target]
        return image

    offset, count = struct.unpack("<II", read(cache + 0x1C0, 8))
    for i in range(count):
        address, _, _, path, _ = struct.unpack("<QQQII", read(cache + offset + 32 * i, 32))
        yield read(cache + path, 1024).split(b"\0")[0].decode(), lambda a=address + slide: load(a)


def scan(image):
    """Returns a set of (key, type or None for a write, domain or None). Type "suite" gives the name of a domain."""
    areas = {}
    for name, start, size, *_ in image.sections:
        areas.setdefault(name, []).append((start, start + size))

    def inside(name, address):
        return any(a <= address < b for a, b in areas.get(name, ()))

    def text(address):
        return image.read(address, 200).split(b"\0")[0].decode("utf-8", "replace")

    def cfstring(address):
        flags = image.read(address + 8, 4)
        if address % 8 or flags not in (b"\xc8\x07\0\0", b"\xd0\x07\0\0"):
            return None
        raw = image.read(address + 24, 8)
        length = struct.unpack("<Q", raw)[0] if len(raw) == 8 else 0
        if not 0 < length < 200:
            return None
        wide = flags[0] == 0xD0
        return image.read(image.pointer(address + 16), length * (1 + wide)).decode("utf-16-le" if wide else "utf-8", "replace")

    selectors = {a: text(image.pointer(a)) for start, end in areas.get("__objc_selrefs", ()) for a in range(start, end, 8)}
    if not set(selectors.values()) & (set(READ) | WRITE) and not any(n in CF or n.startswith(STORAGE) for n in image.symbols.values()):
        return set()
    data = [(s, s + z) for name, s, z, *_ in image.sections if name in ("__const", "__got", "__data")]

    def loaded(address):
        """What a register holds after reading memory at this address."""
        if address in selectors:
            return "sel", selectors[address]
        if address in image.symbols:
            return "sym", image.symbols[address]
        if any(a <= address < b for a, b in data):
            target = image.pointer(address)
            value = cfstring(target) if target else None
            return ("str", value) if value else ("ptr", target) if target else None

    found, helpers, starts = set(), {}, sorted(set(image.starts))
    begins = set(starts)
    codes = [(start, image.read(start, size)) for name, start, size, *_ in image.sections if name == "__text"]

    def swift_string(low, high):
        """The Swift string held in two registers."""
        if low and high and low[0] == high[0] == "num" and high[1] >> 60 == 0xE:
            raw = (low[1].to_bytes(8, "little") + high[1].to_bytes(8, "little"))[:high[1] >> 56 & 15]
            return raw.decode("ascii", "replace") if raw and all(32 < c < 127 for c in raw) else None
        if low and high and low[0] == "num" and high[0] == "ptr" and low[1] >> 48 in (0xD000, 0xF000):
            value = text(high[1] + 32)
            return value if len(value.encode()) == low[1] & 0xFFFFFFFF else None

    def functions(wanted):
        """Functions that call, or load, one of the wanted addresses."""
        for base, code in codes:
            marked = set()
            for m in CALL.finditer(code):
                i = m.end()
                if base + i + struct.unpack_from("<i", code, i - 4)[0] in wanted:
                    marked.add(bisect.bisect_right(starts, base + m.start()) - 1)
            for n in sorted(marked - {-1}):
                end = starts[n + 1] if n + 1 < len(starts) else base + len(code)
                yield starts[n], code[starts[n] - base:end - base]

    def walk(wanted):
        for function, code in functions(wanted):
            base = function
            regs, stack = {r: ("arg", r) for r in (RDI, RSI, RDX, RCX)}, {}
            for m in EVENT.finditer(code):
                kind, i, b = m.lastindex, m.start(), m.group()
                if kind == 1:
                    target = base + i + 7 + struct.unpack_from("<i", b, 3)[0]
                    reg = (b[2] >> 3) + (8 if b[0] == 0x4C else 0)
                    if b[1] == 0x8B:
                        regs[reg] = loaded(target)
                    elif inside("__cfstring", target):
                        regs[reg] = "str", cfstring(target)
                    else:
                        regs[reg] = "ptr", target
                    continue
                if kind == 2:
                    a, c = (b[2] >> 3 & 7) + (8 if b[0] & 4 else 0), (b[2] & 7) + (8 if b[0] & 1 else 0)
                    if b[1] == 0x89:
                        a, c = (b[2] & 7) + (8 if b[0] & 1 else 0), (b[2] >> 3 & 7) + (8 if b[0] & 4 else 0)
                    regs[a] = regs.get(c)
                    continue
                if kind == 3:
                    if b[2] & 7 not in (4, 5):
                        held = regs.get((b[2] & 7) + (8 if b[0] & 1 else 0))
                        regs[(b[2] >> 3 & 7) + (8 if b[0] & 4 else 0)] = loaded(held[1]) if held and held[0] == "ptr" else None
                    continue
                if kind == 4:
                    regs[b[1] - 0xB8 + (8 if b[0] == 0x49 else 0)] = "num", struct.unpack_from("<Q", b, 2)[0]
                    continue
                if kind == 8:
                    reg = (b[2] >> 3 & 7) + (8 if b[0] & 4 else 0)
                    slot = b[3:] if b[2] & 7 == 5 and not b[0] & 1 else None   # [rbp+x]
                    if b[1] == 0x8B:
                        regs[reg] = stack.get(slot)
                    elif slot:
                        stack[slot] = regs.get(reg)
                    continue
                if kind == 9:
                    held = regs.get((b[2] & 7) + (8 if b[0] & 1 else 0))
                    if b[2] & 7 != 4:
                        regs[(b[2] >> 3 & 7) + (8 if b[0] & 4 else 0)] = \
                            ("num", held[1] + struct.unpack("b", b[3:])[0]) if held and held[0] == "num" else None
                    continue
                callee, target = None, 0
                if kind == 5:
                    target = base + i + 5 + struct.unpack_from("<i", b, 1)[0]
                    callee = image.symbols.get(target)
                    if not callee and target not in begins:
                        continue   # a jump inside the function, or no real instruction
                elif kind == 6:
                    callee = image.symbols.get(base + i + 6 + struct.unpack_from("<i", b, 2)[0])
                else:
                    held = regs.get((b[-1] & 7) + (8 if len(b) == 3 else 0))
                    callee = held[1] if held and held[0] == "sym" else "_objc_msgSend"

                def string(r):
                    held = regs.get(r)
                    if held and held[0] == "ptr" and inside("__cstring", held[1]):
                        return text(held[1])
                    if held and held[0] == "num":
                        return swift_string(held, regs.get(NEXT.get(r)))
                    return held[1] if held and held[0] == "str" else None

                def use(kind, key, domain=None):
                    held = regs.get(key)
                    if string(key):
                        found.add((string(key), kind, domain))
                    elif held and held[0] == "arg" and i < 1200:
                        helpers.setdefault(function, {}).setdefault((held[1], kind), domain)

                result = None
                if callee == SWIFT:
                    held = regs.get(RDI)
                    result = ("str", string(RDI)) if string(RDI) else held if held and held[0] == "arg" else None
                elif callee and callee.startswith(STORAGE):
                    for key in (RDI, RSI, RDX):
                        if regs.get(key) and regs[key][0] == "num" and string(key):
                            use(next((v for k, v in KINDS.items() if k in callee), "any"), key)
                elif callee in SAME:
                    result = regs.get(SAME[callee])
                elif callee in CF:
                    kind, key, domain = CF[callee]
                    use(kind, key, string(domain))
                elif callee == "_objc_msgSend" and regs.get(RSI) and regs[RSI][0] == "sel":
                    selector = regs[RSI][1]
                    if selector in UNSURE and regs.get(RDI) != ("defaults",):
                        pass
                    elif selector == "standardUserDefaults":
                        result = ("defaults",)
                    elif selector in READ:
                        use(READ[selector], RDX)
                    elif selector in WRITE:
                        use(None, RCX)
                    elif selector == "initWithSuiteName:":
                        result = ("defaults",)
                        if string(RDX):
                            found.add((string(RDX), "suite", None))
                    elif selector == "stringWithUTF8String:":
                        result = regs.get(RDX)
                elif target in helpers:
                    for (key, kind), domain in list(helpers[target].items()):
                        use(kind, key, domain)
                for r in LOST:
                    regs.pop(r, None)
                regs[RAX] = result

    wanted = {a for a, name in selectors.items() if name in READ or name in WRITE or name == "initWithSuiteName:"}
    wanted |= {a for a, name in image.symbols.items() if name in CF or name.startswith(STORAGE)}
    for _ in range(4):
        known = set(helpers)
        walk(wanted)
        wanted = set(helpers) - known
        if not wanted:
            break
    return found


def summary(found):
    """{(key, domain): [types, written]} without the suites."""
    result = {}
    for key, kind, domain in found:
        if kind != "suite":
            entry = result.setdefault((key, domain or "-"), [set(), False])
            if kind:
                entry[0].add(kind)
            else:
                entry[1] = True
    return result


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--system":
        images = [load() for path, load in from_system() if path.rsplit("/", 1)[-1] == sys.argv[2]]
    elif len(sys.argv) == 2 and sys.argv[1][0] != "-":
        images = [from_file(sys.argv[1])]
    else:
        sys.exit(__doc__)
    if not images or not images[0]:
        sys.exit("no Intel code found")
    for (key, domain), (kinds, written) in sorted(summary(scan(images[0])).items(), key=lambda x: (x[0][0].lower(), x[0][1])):
        print(key, "/".join(sorted(kinds)) or "-", domain, "both" if kinds and written else "written" if written else "read", sep=" | ")


if __name__ == "__main__":
    main()
