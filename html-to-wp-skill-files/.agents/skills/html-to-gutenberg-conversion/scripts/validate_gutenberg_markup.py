#!/usr/bin/env python3
"""Lightweight Gutenberg serialisation sanity checker."""

import json
import re
import sys
from pathlib import Path

COMMENT_RE = re.compile(r"<!--\s*(/)?wp:([a-zA-Z0-9_/-]+)(?:\s+({.*?}))?\s*(/)?\s*-->", re.S)

def fail(msg):
    print(f"FAIL: {msg}")
    return 1

def main(path):
    text = Path(path).read_text(encoding="utf-8")
    if re.search(r"<\s*script\b", text, re.I):
        return fail("script tag detected")
    if re.search(r"\son[a-z]+\s*=", text, re.I):
        return fail("inline event handler detected")
    if re.search(r"javascript\s*:", text, re.I):
        return fail("javascript: URL detected")

    stack = []
    for m in COMMENT_RE.finditer(text):
        is_close, name, attrs, self_close = m.groups()
        if attrs:
            try:
                json.loads(attrs)
            except Exception as e:
                return fail(f"invalid JSON attrs for {name}: {e}")
        if self_close:
            continue
        if is_close:
            if not stack:
                return fail(f"unexpected closing block {name}")
            expected = stack.pop()
            if expected != name:
                return fail(f"mismatched closing block {name}, expected {expected}")
        else:
            stack.append(name)

    if stack:
        return fail(f"unclosed blocks: {stack}")

    print("PASS: Gutenberg serialisation sanity checks passed")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: validate_gutenberg_markup.py <file.html>")
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
