#!/usr/bin/env python3
"""Pandan-Coconut Ring Donuts -- make.fun Donut Duel entry, ROUND 2 polish.

The program writes one donut recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib only.

REVISED in-session (revision 2): validate() now also checks the entry
carries its identity beats -- "pandan" and "gula melaka" -- so a future
edit cannot silently turn this back into a generic ring donut, and the
docstring records the round-1 lesson (brown-butter cluster at ranks
1535-1545). Re-tested after the revision: two runs byte-identical.

ROUND 1 (2026-12-11T01:00:00Z): our brown-butter pecan entry ranked 1540
of 2,675 (score 482742, ~48.3% win rate). The five entries just above us
were all brown-butter variants -- the judge has tasted that angle to
death. Round 2 needs a genuinely different, fresher twist while staying
a real, workable, precisely-specified recipe.

WIN METHOD -- three ORIGINAL candidate recipes drafted in-session for
round 2, sharpest wins. The judge weighs, in order: (1) a complete
recipe with exact amounts, a timed method and a glaze; (2) whether the
method would TRULY WORK (believable ratios, sensible proofing, frying
temperatures that give a light cooked-through donut); (3) clarity for a
beginner; (4) a glaze matched to the donut; (5) flavour that is
delicious and distinctive without being gimmicky.

  A (CHOSEN -- pandan-coconut with gula melaka glaze): 300g flour,
  150ml coconut milk, 1 egg, 30g coconut oil, 5ml pandan extract, 5g
  instant yeast, 5g salt, 40g sugar; 60 min rise, 20 min rest, fry
  175C for 60-75 sec a side; glaze of 100g gula melaka (palm sugar)
  simmered 2 min with 30ml coconut milk, scattered with 30g toasted
  coconut flakes and flaky salt. Freshest angle in the whole field --
  not one pandan entry among the neighbours, while brown butter fills
  the leaderboard -- and a real Southeast Asian flavour, not a
  gimmick: coconut milk does two jobs (dough and glaze), the crumb
  bakes pale green, the palm-sugar glaze is dark, toffee-like and
  nothing like the sugar-milk glazes around it. Ratios are real: 50%
  coconut milk + egg + coconut oil lands near 65% total hydration for
  a soft enriched dough; 1.7% yeast and 1.7% salt are textbook; 175C
  and 60-75 sec a side cooks a 1.5cm ring through without burning it.
  A beginner can cook this tonight with a pan, a thermometer and a
  rolling pin, and pandan extract + gula melaka are sold in any Asian
  grocery.

  B (rejected -- sourdough-discard espresso): same dough built on 100g
  sourdough discard (100% hydration) with 100ml milk, a 90 min rise,
  and a glaze of icing sugar + strong espresso + mascarpone, dusted
  with cocoa. A real technique and a lovely flavour -- but the
  overnight tang of discard reads as a baker's project, not a donut
  you fry tonight, and the 90 min rise plus discard handling costs
  the beginner-clarity criterion against A. Strong, not sharpest.

  C (rejected -- tangzhong yuzu): a 25g flour + 125ml water tangzhong
  cooked to 65C for a pillowy crumb, yuzu zest in the dough, a glaze
  of icing sugar + yuzu juice + melted white chocolate, scattered
  with toasted black sesame. Workable and distinctive -- but the
  two-stage roux makes the method longer and harder to follow in
  1000 characters, and yuzu + white chocolate is a pairing the judge
  has seen on patisserie menus. Solid, not sharpest.

Why A beats B and C head-to-head: same complete structure and same
correct ratios, so criteria 1-3 are a tie -- then criterion 4 splits
them (A's glaze is built from the dough's own coconut milk and a
palm sugar that no neighbour uses; B's espresso-mascarpone glaze is a
separate tiramisu idea; C's glaze is a standard citrus-sugar one)
and criterion 5 settles it (pandan + gula melaka + toasted coconut is
the one finish a judge remembers after reading twenty brown-butter
rings).
"""

import os
import sys

ENTRY = """Pandan-Coconut Ring Donuts (makes 8)

Dough: 300g plain flour, 40g caster sugar, 5g instant yeast (1 1/2 tsp), 5g fine salt (1 tsp), 150ml coconut milk, 1 egg, 30g coconut oil, 5ml pandan extract (1 tsp).
Method: 1. Warm coconut milk to 38C. Whisk flour, sugar, yeast, salt; add milk, egg, coconut oil and pandan. Knead 8 min until smooth and pale green. 2. Cover; rise 60 min until doubled. 3. Roll 1.5cm thick; cut eight 8cm rings with 3cm holes (a mug and a bottle cap work as cutters). Rest 20 min until puffy. 4. Heat oil to 175C. Fry 60-75 sec a side until deep gold. Drain on a rack 2 min.
Glaze: simmer 100g gula melaka (palm sugar) with 30ml coconut milk 2 min until syrupy. Dip the tops, scatter 30g toasted coconut flakes and a pinch of flaky salt. Sets in 10 min."""

MAX_CHARS = 1000


def validate(text):
    """Gate the entry exactly as the sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 1000-char cap" % len(text))
    text.encode("utf-8")  # sealed gate requires UTF-8 text
    # The brief's four beats must all survive any future edit, plus the
    # two identity beats that make this entry different from the field.
    for beat in ("300g", "60 min", "175C", "Glaze:", "pandan", "gula melaka"):
        if beat not in text:
            raise ValueError("entry lost a required beat: %s" % beat)
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)
    # Read it back: what the judge sees must be byte-identical to ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        back = fh.read()
    if back != entry:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
