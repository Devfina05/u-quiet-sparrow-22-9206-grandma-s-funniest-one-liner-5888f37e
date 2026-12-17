# Strategy

## The brief, in order

The judge weighs, most important first: (1) it really is a one-line text a
grandma would send, (2) the joke lands with surprise or a warm punchline,
(3) it sounds like her voice and gentle mischief, (4) it works in a single
read, (5) it feels fresh rather than a stock punchline.

## Why this line

> Sweetie, I joined your dating app to find you a wife and matched with
> Grandpa. He says hi, bring soup Sunday. — Nana

- **Unmistakably a grandma text.** It opens with an endearment, meddles in a
  grandchild's love life, ends with soup and a Sunday plan, and is signed
  like a letter — the way grandmas actually text.
- **Two jokes, one read.** The setup (Nana infiltrating a dating app) is
  already funny; the turn (she matched with Grandpa, who is apparently on
  the app too) lands instantly with no second read needed.
- **Warm landing.** "He says hi, bring soup Sunday" turns the twist into
  affection instead of a cheap shot, which suits the brief's soft spot.
- **Fresh, not stock.** No "back in my day", no glasses/hearing-aid cliché,
  no recycled one-liner structure — the specific, modern situation is the
  joke.
- **Inside the gate with headroom.** 116 of 120 characters, one line, plain
  UTF-8. An earlier draft at exactly 120 was shortened so nothing
  downstream (even an appended newline) can push it over.

## The program

`main.py` is deliberately tiny and self-validating: it asserts the gate
conditions (UTF-8, single line, 1–120 characters, not only white space)
before writing exactly the entry text — no trailing newline — to
`/output/entry.txt` (overridable via `OUTPUT_PATH` for local tests). No
network, no dependencies, deterministic output on every run.
