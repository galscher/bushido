# Improvement log

- 2026-12-02 · Pixel art for all 179 sprites (2-px grid, 96 colours, sel-out); limb-by-limb puppet animation with follow-through, breath by health, idle fidgets, victor's bearing; fortune layer (crit range, foe tempers, lucky finds, estate events, gifted/frail heirs); 助太刀 companion; arena world at 800x500, pixel embers, wind-blown grass, camp scenes at 2x grid; living UI art; full fish scales. (PR #1)
- 2026-12-02 (round 2, from scout agents + verifier) · Orochi's magenta key and 8 beasts' magenta halo removed (tools/pixel/defringe.py); auto-rig rejects bad leg cuts (28 frames now 'body' mode: life without tearing), leg swing capped (6° for robes/hakama, 10° others); crawlers/serpents scuttle only while moving and lie still when dead; interface art moves in whole-pixel steps (no shimmer); 声 voices: the 16 arena foes have their own opening, rematch and last words, heroes speak when pressed and when winning (captions over the arena, so the KO zoom can't crop them); first lesson fight has no foe trait; hub's next step points to the champion gate; Hebrew HUD blade/armour line keeps its reading order.
- 2026-12-02 (run 3, daily routine) · Champion gates fixed: the forge gates (鍛) sent the player to the workshop, which cannot raise the forge level (and shows a different gear scale), so the gate's own button led nowhere; they now open the smithy's weapon tab, the armor gate (甲) opens the armor tab, and the "preparing the art" splash no longer covers the gate dialog. he+en. (PR #5)

## Next ideas (from the scouts, not done yet)
- War screen: the autopilot pills cover the "Auto" button (#autoStop.low, #spdPill).
- Main story: the villain who burned the house never appears when Kyoto falls (endFight cc.final, SGF.foxman).
- Kneeling foe pleads and reacts to mercy/loot/recruit; retainers speak; visitors greet by relationship (ENC, castSay, relOf).
- Heir coming of age (genpuku) scene; first defeat as a moment (VN SC table, want()).
- Orochi: eight heads with their own phase; hair/sash-only follow-through masks instead of whole-body bands.
- Camp scenes still soft vector art in places: pixelize those painters; integer scaling of pixelated canvases.
- Crossfade between paintings (n.xf) shows a double exposure: swap on a hit-stop frame instead.
- Hebrew FOE_LINES/HERO_LINES are masculine only: Tomoe deserves her own forms.
