# What the owner already saw or said

Local file (Claude, 2026-11-17): keep it when this skill is updated.

Use when the answer is in his own history: "what did I see about X", "what did we say on that call", "pull together what I've looked at on X". This is private material: it stays on this Mac and out of any brief that leaves it.

1. **claude-mem first**: `search` with the topic, `timeline` around the hits, then `get_observations` for the ones worth reading.
2. **Screen and audio history**: use the `claude-mem:screenpipe` skill, whose helper runs `search --start <ISO> --end <ISO> --query "<words>" --type all --limit 20` (the helper lives in the current claude-mem plugin folder, `16.0.4/skills/screenpipe/` on 2026-11-22; the 15.19.0 path is gone). Or read `~/.claude/skills/screenpipe-api/SKILL.md` and query the Screenpipe REST API at `localhost:3030` (health check 200 on 2026-11-22). Keep the window as narrow as the question allows. `--type ocr` is what was on screen, `--type audio` is what was said.
3. **Themes across several conversations or notes**: follow "Synthesizing themes from saved conversations or notes" in this skill's `SKILL.md` on the hits from steps 1 and 2.
4. **Keep what matters**: write the useful passages to a file and run the same helper with `save --file <path> --project <name> --title "<title>"`, so the next search finds them in claude-mem.

Return what was found with the time and the app or speaker for each item, and say which windows were searched. In a deep run each kept passage is one source of type `own`, and its note goes in the topic's notes folder unless it names clients, money or people, which stay in their own category.

Done when each claim names when and where he saw or said it, or the reply says nothing was found in the windows searched.
