"""Edge-case fuzz string corpus: Unicode, RTL, homoglyphs, injection, bounds."""

from __future__ import annotations

import random

UNICODE_CASES = [
    "café",
    "naïve façade",
    "日本語テスト",
    "emoji 🚀🔥",
    "é_combining_marks",
    "ＡＢＣ fullwidth",
    "\u202egnp.exe_rtlo",
    "zero\u200bwidth\ufeffjoiner",
    "zwsp\u200bhere",
    "lone\ud800surrogate",
    "\U0001f600" * 5,
    "Ωμέγα",
]
HOMOGLYPHS = [
    "pаypal.com",  # Cyrillic a
    "аpple.com",  # Cyrillic a
    "gооgle.com",  # Cyrillic o
    "раypal",  # Cyrillic p/a
    "rnicrosoft.com",  # rn ligature trick
    "l33t-speak",
]
INJECTIONS = [
    "' OR '1'='1",
    "'; DROP TABLE users; --",
    "<script>alert(1)</script>",
    '"><svg onload=alert(1)>',
    "../../etc/passwd",
    "..\\..\\windows\\system32",
    "${7*7}",
    "{{7*7}}",
    "%0d%0aSet-Cookie: evil=1",
    "\r\nInjected: yes",
    "a' UNION SELECT password FROM users --",
    "<img src=x onerror=alert(1)>",
    "javascript:alert(1)",
    "//evil.example/%2e%2e/admin",
]
BOUNDARIES = [
    "",
    " ",
    "  padded  ",
    "a" * 10000,
    "null\x00byte",
    "line1\nline2\rline3",
    "\t tabs\t",
    "0",
    "-0",
    "99999999999999999999999999",
    "1e999",
    "NaN",
    "Infinity",
    "-Infinity",
    "true",
    "false",
    "None",
    "{not json}",
    "[1,2,",
    '"unterminated',
    "back\\slash",
]
CONTROL = [
    "".join(chr(i) for i in range(1, 32)),
    "bell\x07ring",
    "escape\x1b[31mred\x1b[0m",
    "del\x7fchar",
]

CATEGORIES = {
    "unicode": UNICODE_CASES,
    "homoglyphs": HOMOGLYPHS,
    "injections": INJECTIONS,
    "boundaries": BOUNDARIES,
    "control": CONTROL,
}


def corpus(category=None):
    if category is None:
        out = []
        for name, items in CATEGORIES.items():
            out += [{"category": name, "value": item} for item in items]
        return out
    if category not in CATEGORIES:
        raise ValueError(f"unknown category: {category}")
    return [{"category": category, "value": item} for item in CATEGORIES[category]]


def sample(category, rng):
    items = CATEGORIES[category]
    return rng.choice(items)


def random_case(seed=42):
    rng = random.Random(seed)
    categories = sorted(CATEGORIES)
    category = rng.choice(categories)
    return {"category": category, "value": sample(category, rng)}


def mutate(value, rng):
    text = str(value)
    op = rng.choice(["truncate", "dup", "flip", "insert-control"])
    if op == "truncate" and text:
        return text[: rng.randint(0, len(text))]
    if op == "dup":
        return text + text
    if op == "flip" and text:
        pos = rng.randrange(len(text))
        return text[:pos] + chr((ord(text[pos]) + 1) % 0x110000) + text[pos + 1 :]
    return text[:1] + "\x00\x07" + text[1:]
