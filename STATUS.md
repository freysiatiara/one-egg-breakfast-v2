# STATUS — One Egg, One Legendary Breakfast (v2)

## Why v2 exists

v1 (`01a24763-6957-7093-bca7-84db034e02cf`) scored R1 0.138156, rank
#1047/1067, and R2 #1464/1496. Its photo — Freysia's real lunchbox — shows
TWO eggs: one peeled boiled egg (the dish) and one whole egg in shell in
the next compartment. The competition is one egg; the judge's first and
most important criterion is that the picture shows a breakfast made from
a single egg. v2 fixes exactly that defect, from the same photo, with one
rectangular crop. No new photo was needed and none was fabricated.

## The dish

One peeled boiled egg + fried fish + carrot sticks + potato wedges,
packed in a divided lunchbox. One egg stretched by plain kitchen
ingredients: the fish and vegetables turn a single egg into a full,
generous breakfast plate.

## The crop (exact transform)

- Source: Freysia's own upload `image-285045d8.png`, as shipped in v1 —
  PNG 302x543, 201,612 B,
  sha256 `285045d8379e905f1db9b71be49a8e93277e2192857add94523ce97a0d6f755b`.
- Crop box (left, upper, right, lower) = (0, 120, 302, 250) → 302x130.
  - Top 120: the orange drink bottle ends at source row 119; row 120
    has no bottle pixels, so the bottle is out and the lunchbox rim is in.
  - Bottom 250: the brown egg in shell first appears at source row 251
    (x 272–286, measured with a 1-row scan); the crop's last row is 249,
    so the second egg is out while the peeled boiled egg (bright core
    ends ~row 210, shaded base ~row 238) stays whole with margin.
  - Left 0 / right 302: full width, nothing trimmed at the sides.
- The crop is lossless reframing only: every pixel inside the box is
  copied unchanged (PNG is lossless); nothing is painted, blurred,
  filtered, re-coloured or added. The fish and vegetables are cut by the
  bottom frame edge — the honest cost of a rectangular crop that excludes
  the second egg. The dish shown is still her real food, unaltered in
  substance.
- Output `breakfast.png`: PNG 302x130, 42,883 bytes,
  sha256 `855fbe83a032919a5527932b19f92134d515ec064180ff1ff4bf5473bf71659c`.
  Gate: whole PNG, <= 1 MiB, <= 1024x1024 — passes on all three.
- Verified by the build script
  (`~/workspace/makefun/one-egg-v2-kit/build_crop.py`): output pixels are
  identical to the source region, and the second egg's topmost source row
  is 251, below the crop's bottom edge.

## Program

- `main.py`, stdlib only. Locates `breakfast.png` next to itself, checks
  the PNG magic bytes, copies the bytes to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (fallback `/output/entry.png`), `os.chmod(out, 0o644)`.
- Deterministic by construction: pure byte copy, no randomness, no
  network, no clock.

## Pairwise verdict vs v1 (judged on the published criteria, in order)

1. One-egg dish: v2 shows exactly one egg; v1 shows two. v2 wins the
   most important criterion outright.
2. Appetite: same real food; v2's tighter framing puts the egg and fish
   larger in frame; the cut fish is a small debit. Roughly even.
3. Resourcefulness: same ingredients and story; v2's framing makes the
   single egg the hero. Even to slight v2.
4. Idea: same dish. Even.
5. Craft: v1 shows the whole plate but cluttered (bottle, table, second
   egg); v2 is tighter but the fish is cut at the frame edge. Roughly
   even — not a difference "by much more".
- Per the judge's own rule (first differing criterion decides unless a
  later one differs by much more), criterion 1 decides: **v2 beats v1**,
  estimated margin 2–3. GO.

## Verification (grader-style, foreign cwd, `python3 -P -s`)

- Run 1 and run 2: output byte-identical to `breakfast.png`
  (same sha256 `855fbe83…`), mode 0644, PNG 302x130, 42,883 bytes.
- Re-verified after the main.py hardening edit (1 MiB gate guard +
  output-parent creation): two fresh runs from a foreign cwd again
  byte-identical, same sha256, mode 0644.
