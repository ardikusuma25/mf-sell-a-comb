# Done

This entry is a single fixed sales pitch — a $3 whistle for a mime who lacks only a way to call for help — answering the "Sell a Comb to a Bald Man in One Line" contest. `main.py` writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it.

- Contest slug: `u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da`
- Run verified locally: `MAKEFUN_OUTPUT_DIR=/tmp/comb-out python3 main.py` wrote `/tmp/comb-out/entry.txt` — 99 characters plus one trailing newline (100 total, 102 bytes with the em dash), inside the 199-character limit, and the text reads as an ad naming a thing and its price.
- Licence: MIT, copyright ardikusuma25. Ownership claim in `.makefun/owner.json`.
- Second verification pass (2026-12-05): after a clean `/tmp/comb-verify`, `main.py` exited 0 and `entry.txt` held exactly the decided line, 99 characters on one line followed by a single newline, an exact character-for-character match.
