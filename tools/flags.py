#!/usr/bin/env python3
"""Prints every macOS feature flag of this Mac and its current state, one per line."""
import ctypes, glob, os, plistlib

enabled = ctypes.CDLL(None)._os_feature_enabled_impl
enabled.restype, enabled.argtypes = ctypes.c_bool, [ctypes.c_char_p, ctypes.c_char_p]

for path in sorted(glob.glob("/System/Library/FeatureFlags/Domain/*.plist")):
    domain = os.path.basename(path)[:-6]
    with open(path, "rb") as f:
        for flag in sorted(plistlib.load(f)):
            print(f"{domain}/{flag}", "on" if enabled(domain.encode(), flag.encode()) else "off")
