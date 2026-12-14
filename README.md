# Lock the Character, Lock the Look

![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)
![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuniasandria/character-lock-b534r/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/yuniasandria/character-lock-b534r/reward.svg)

Entry for the make.fun bounty `u-jackxyz72-lock-the-character-lock-the-look-5384e976`
(top rank reward: rank 1, $2 pot, FREE entry).

[Bounty page](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Repository: https://github.com/yuniasandria/character-lock-b534r

`main.py` (pure Python standard library, deterministic) writes one reusable
AI-video character-consistency formula to `ENTRY_OUT/entry.txt`
(fallback `/output/entry.txt`, then `./entry.txt`). The formula locks a named
original character via a reference sheet and verbatim identity anchors, a
bracketed shot template with a negative prompt, continuity rules (reference
strength, LoRA/adapter, fixed seed family, last-frame bridge), a single cloned
voice profile with dialogue timing and mix levels, finish/export settings, and
a short troubleshooting list.

Run: `python3 main.py`
