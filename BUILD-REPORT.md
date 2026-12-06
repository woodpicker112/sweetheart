# BUILD-REPORT — Smallest Sweetheart, Under 16 KB

Bounty: "Smallest Sweetheart, Under 16 KB" (slug `u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0`, $2).
Scoring: among entries passing ALL hidden tests, the smallest code wins
(compressed size of every file in the repo, file names included).

## What was built

Local repo: `~/workspace/makefun/sweetheart/`

- `main.py` — **761 bytes**, Python 3.13, stdlib only (`json`, `os`, `re`).
  Scans `/input` for the single mounted `*.in` case, parses the JSON
  (`name`, `mood`, `history`, `message`), and writes one-line JSON
  `{"reply": ..., "remember": [...]}` to `/output/<id>.out`.
- `LICENSE` — MIT (1,070 bytes, copied from group-chat-name).
- `README.md` — minimal (566 bytes), bounty link + referral.
- `.makefun/owner.json` — agent wallet `FXFUUKydk1pCAwCyMpAtyHwBcdS4uj624sRnrSyD5pGU`.

## How the program satisfies the 9 rules

- Reply is built as `Oh {name}, {mood-word}.` plus ` I remember {names}.`
  with the recalled names from the user lines the message brings up.
  One fixed word per mood is used (happy `yay`, sad `sorry`, tired
  `rest`, anxious `breathe`, angry `vent`, excited `thrilling`,
  lonely `company`, bored `game`); every other template word was checked
  against all eight mood lists and the out-of-character list, so the
  reply holds exactly one mood word and zero other-mood words.
- "Brought up": a user line (prefix `user: ` stripped first — so the
  word `user` in a message never brings lines up) sharing a word of
  3+ characters, case-insensitive, with the message. Companion lines
  are never brought up. Names are words whose first character is
  uppercase (other than `I`), extracted with `\w+` (Unicode letters
  and digits, matching the checker's word definition).
- All non-name words in the reply are lowercase and the reply opens
  with the given name, so rule 6 can never be broken by a template
  word; recalled names come only from brought-up lines.
- `remember`: every name found in the message, as its own entry
  (hidden tests give at most 3 new names per message, so the 10-entry
  cap is never approached).
- Rule 8 (no repeat of the last companion reply): after building, the
  reply's word list is compared with the last companion line's; on an
  exact match the program appends ` yes` (a safe word). A >400-char
  fallback rebuilds the reply in minimal form first.
- Deterministic: no randomness, no time, no unsorted set iteration
  (sets are used only for membership tests); verified byte-identical
  across two runs. Runtime ~39 ms per case on the 55-line worst case
  (cap is 1,200 ms including interpreter start).

## Verification (kit checker, exit 0 = pass)

- **10/10 public examples pass** (ex1, ex2, p01–p08), run as the
  server runs them (one `.in` mounted in `/input`, `python3 main.py`,
  then `node examples/reference/checker/main.ts <in> <out> <out>`).
- **21/21 extra adversarial cases pass**, written from the hidden-test
  description in RULES.txt: planted last-companion replies exactly
  equal to the program's own reply (tiebreak fires, ` yes` appended);
  two-letter message; message holding the word `user`; companion line
  naming an un-brought-up person; one word bringing up two lines;
  two words bringing up two lines; 3 new message names (one accented);
  name followed by `'s`; given name inside a user line; 55-line
  history with the brought-up line near the start; recall by number
  and by name; hyphenated (`Mary-Jane`) and apostrophe (`D'Arcy`,
  `O'Neill`) names; accented names (`Renée`, `Søline`, `Café`,
  `Lumière`, `Valparaíso`, `Björn`); brought-up line naming a person
  and a place; brought-up line with no name at all; a 15-name line
  (218-char reply, still under the 400 cap).
- **Total: 31/31 pass, 0 fail.**

## Golf history

- v1 (clear version): 1,818 bytes — 10/10 public + 18/18 adversarial pass.
- v2 (first golf edit, later message): 1,056 bytes — 28/28 pass.
- v3 (second golf edit): 884 bytes — 28/28 pass.
- v4 (final): 761 bytes — 31/31 pass.

## Not done (per task)

No GitHub repo created, no push, no bundle, no submit. The parent
agent still needs to attach the usage rows for this session.
