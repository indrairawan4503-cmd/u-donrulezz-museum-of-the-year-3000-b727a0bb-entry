# NOTES — Variant A (plastic fork)

## Final label (177 characters)

Ceremonial trident, c. 2024. Priests speared food offerings upon its four prongs, ate the god's share themselves, then reverently discarded the sacred weapon after a single use.

- Characters: 177 (1–200, within the 150–199 target band)
- Bytes: 177 (ASCII only), one line, no trailing newline, English, original.

## Versions tried

- v1 (146c): "...then devoured the god's share themselves in a rite called lunch." — first draft; "devoured" too lurid, "rite called lunch" explains the joke instead of trusting the reader.
- v2 (144c): Opened "Plastic fork, c. 2024." — naming the object kills the misreading; the curator should call it a trident, not a fork.
- v3 (145c): "...in the daily rite known as lunch." — same explaining-the-joke problem as v1; "daily rite" adds nothing.
- v4 (160c): "...then cast the sacred weapon aside after a single use." — first disposable-twist draft; "cast aside" is vague and the sentence rhythm sags.
- v5 (156c): "...then discarded the sacred weapon after one use." — tighter than v4, but "one use" is weaker than "a single use" and the line still lacks a second laugh.
- v6 (167c): "...then discarded the sacred weapon after a single rite." — the version first written into main.py; "single rite" is flat and unclear (a rite is not a use-count).
- v7 (172c): "...after a single noon rite." — "noon rite" is a nice lunch hint, but it reintroduces explaining and muddies the disposable twist.
- v8 (177c, FINAL): "...then reverently discarded the sacred weapon after a single use." — "reverently discarded" is the winning oxymoron: it names the true single-use plastic-fork fact while staying fully in the curator's deadpan voice.

## Why v8 wins against the 5 judge criteria

1. It is unmistakably a year-3000 museum label beside an ordinary object from today ("Ceremonial trident, c. 2024"), not a caption about something else.
2. The joke lands on first read — priests eating the god's share, then reverently throwing the sacred weapon away — with the laugh inside the line, no explanation around it.
3. The humour is the misreading itself: everything is true about a plastic fork (four prongs spear food, it lifts food to the mouth, it is used once and thrown away), made absurd by treating it as a sacred ritual weapon.
4. It reads like a real museum label: short, straight-faced, confident, no throat-clearing ("Behold...", "This is..."), no self-explanation.
5. The object/angle is fresh: not "fork = tiny pitchfork for devils" or a food joke, but a priestly food-offering rite with a disposable sacred weapon — two true facts (spearing + single use) turned into one coherent misreading.

## Validation

- `python3 main.py` run twice: /output/entry.txt byte-identical both times (sha256 9fc11eb4cec1126ed531f068742ee74ac812721ceae829d9c601216dbd60965c).
- Character count: 177 chars / 177 bytes; 1 line; no trailing newline.
- Read-only simulation (copy to /tmp, chmod -R a-w, run main.py): exit 0, output identical to normal run (repo-root copy correctly guarded by try/except OSError).
- LICENSE line 1 is exactly `SPDX-License-Identifier: MIT`; .makefun/owner.json wallet FT1ect39XkeTprHy44WyUFprgHZbEUxAvQkWKspfiuPH; README from official template, no {owner}/{repo} placeholders left.
- Revision: main.py was first written with v6, then revised in-session with the edit tool to v8 ("reverently discarded ... after a single use"), then re-run and re-verified.
