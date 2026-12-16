# qa-fuzz-strings

Corpus of edge-case Unicode, RTL, homoglyph, SQLi/XSS injection, control-character, and boundary strings for fuzz tests. Written in Python for property testing, fuzzing, and load simulation, it runs locally and its test suite is fully testable offline.

## Problem

Fuzz inputs should include the nasty strings humans forget: combining marks, homoglyphs, CRLF injection, and 10k payloads.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. List the injection corpus:

```bash
qa-fuzz-strings injections --json
```

3. One seeded random case:

```bash
qa-fuzz-strings --random --seed 7
```

## Architecture

Categories: unicode (combining, RTL override, zero-width, lone surrogate escapes), homoglyphs (Cyrillic lookalikes), injections (SQLi/XSS/traversal/CRLF), boundaries (empty, huge, numeric edges), and control characters. `mutate` applies seeded truncations/duplications/flips.

## Usage

```python
from qa_fuzz_strings import corpus

for case in corpus("injections"):
    print(case["value"])
```

CLI flags: optional positional `category`, `--random`, `--seed`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
