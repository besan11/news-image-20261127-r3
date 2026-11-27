# news-image-20261127 r3 — THE WORLD TODAY

One front page summing up Friday 27 November 2026: 35 stories, 13 drawn,
a real world map with numbered pins, a UTC timeline, a region bar and a
dated DATE CHECK. Built from zero on the top-20 template (20261120 final
#25, 80.38%) — the "kaya lg dapet 25" build.

## Files

- `render.py` — draws `entry.png` (1024×1024, Pillow). All story data,
  scenes and the map live here; run `python3 render.py`.
- `entry.png` — the finished front page (176,339 bytes).
- `main.ts` — the entry program (Node 22, stdlib only): copies `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`. Run twice, same bytes.
- `check.py` — local consistency check (`python3 check.py` → 0 failed).
- `NOTES.md` — every fact with its source, dating decisions, fixes vs r2,
  template checklist, mock status.
- `fonts/` — Liberation Serif/Sans (regular, bold, italic).
- `LICENSE` — MIT.

## Run

```sh
python3 render.py     # writes entry.png
python3 check.py      # 0 failed
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Status

SUBMIT-READY, mock pending: the deciding mock judge (GLM 5.3 Flash, the
real judge model) is down on every free route at build time (CanTrustAI
daily limit reached; Z.ai 429). No verdict was taken from any other model.
Mock prompts are prepared; run them against GLM when it recovers, and
submit only if the mock shows top-10 capability with ≥2 models agreeing
and zero failed checks. Entries close 29 Nov 07:00 WIB.
