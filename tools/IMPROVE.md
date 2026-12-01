# Bushido daily improvement run

The owner asked for the game to be tested and improved every day without being told what to improve:
animation, pixels, story, content, characters, game states. A change that passes every check is published
to the live game and to GitHub; then the owner gets a short report in Hebrew.

## 0. Live first
- Live game: https://claude.ai/artifact/8kuvSmX9ygJZyQ3YMjJw8J (Artifact tool). GitHub: galscher/bushido (`main`, serves https://galscher.github.io/bushido/).
- Read the artifact (`action: read`, then `path: index.html` for the full page). Other chats edit it too: always start from the newest version, never from an old copy.
- `python3 tools/docs.py extract <page> work/` gives `work/he.html` and `work/en.html`. Every change goes into BOTH languages.
- Load and follow the `bushido-regression-test` and `bushido-anticheat-audit` skills (and `bushido-pixel-art` for art) when they are listed.

## 1. Look before choosing
Play it like a player: `python3 tools/docs.py testcopy work art /tmp/t && (cd /tmp/t && python3 -m http.server 8106 &)`, then
`tools/harness/run.py 8106 he <out>` / `en` (all camp tiles, fights, duel, daily, board, achievements, screenshots) and
`tools/harness/fightrec.py 8106 <out>` (a GIF of a fight). Look at the screenshots and frames yourself.
Pick ONE or TWO improvements a player would notice, for example:
- animation: a move that snaps, a pose without life, a foe kind without its own motion, a cut-in, a transition;
- pixels: an icon or scene still blurry or off-grid, a sprite whose rig cuts badly (re-rig with tools/pixel/rig.py), a background detail;
- story and content: a thin event, a chapter without dialogue, a character with no personal line, a new random camp event, a new rival, a festival, a season effect;
- characters: a hero's personality in fights (taunts, victory lines), heirs' traits shown in play;
- game states: a dead end, a screen with nothing to do, an unclear goal, a confusing button.
Keep a log in the repo (tools/IMPROVE_LOG.md): date, what changed, why. Never repeat an item already in the log.

## 2. Rules for a change
- Small and self-contained, inserted as a clearly commented block (like the 人形 / 運 / 助太刀 / 画素 blocks), Hebrew and English texts.
- Respect `prefers-reduced-motion` and the frame-rate guard `PQ` for anything heavy.
- Never touch: the save seal and signatures, `BSD_API`, shared-table writes, the daily challenge and the two-player duel rules,
  the copyright and ownership notices, the legal pages. Never turn debug hooks on in the published build.
- No copyrighted characters, names or art from other games. Ideas only, rebuilt in Bushido's own style.
- Economy changes only if the expected value stays balanced (simulate it, per the anti-cheat skill). Big redesigns: propose in the report, do not publish.

## 3. Tests (all must pass)
- `run.py` in he, en and view-only (`run.py 8106 he <out> 1`): 0 page errors, no broken art; look at every screenshot.
- `auto.py 8106 he <out> 300` and `en`: 0 errors, fights keep coming.
- `seal.py 8106`: honest save writes, tampered save is flagged and writes nothing.
- `fps.py 8106` against the previous build (4x CPU throttle): no meaningful drop.
- Run at most ~3 browsers at once; rerun anything that looks short.

## 4. Publish
- `python3 tools/docs.py pack <page> work out.html` (refuses a test copy), publish `out.html` to the artifact URL with a short `label`,
  plus changed `art/` files via `files` (root = the art folder's parent). If the publish is refused for a newer version, re-read, re-apply, re-test.
- GitHub: on a branch, `python3 tools/docs.py gh out.html index.html`, copy changed art, commit, push, open a PR and merge it
  (the owner approved daily auto-merge of tested changes). Check `python3 tools/docs.py same out.html index.html`.
- If anything fails and you can't fix it: publish nothing, report what blocked you.

## 5. Report
PushNotification in Hebrew: first sentence = what improved; then what was tested and anything not tested.
If nothing worth changing was found, say so in one short line.
