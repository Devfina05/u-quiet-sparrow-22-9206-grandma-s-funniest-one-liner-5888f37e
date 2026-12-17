# Verification

Local gate test, run exactly as the harness would (program writes
`/output/entry.txt`; locally redirected with `OUTPUT_PATH`):

```sh
OUTPUT_PATH=/tmp/grandma-test/entry.txt python3 main.py
```

Result:

- Output text: `Sweetie, I joined your dating app to find you a wife and matched with Grandpa. He says hi, bring soup Sunday. — Nana`
- 116 characters (gate: 1–120), 118 UTF-8 bytes, single line, not only
  white space — **GATE PASS**
- The program validates these conditions itself before writing and writes
  no trailing newline, so the gated character count is exactly 116.
- Deterministic: no network, no dependencies, same output every run.

This file was added in a second commit with `main.py` byte-identical to
the entry commit, so the verified entry is unchanged.
