# Vetting of the tester sources

Each source folder was vetted with `python3 scripts/skilly_check.py vet <folder>` on 2026-11-28, after the download and before any file in it was read for content. Folder names are the scratch subfolders, one per repo. No code from any folder was run. Output, as printed:

```
### python3 scripts/skilly_check.py vet superpowers
licence: pass. LICENSE: permissive. Keep its text and copyright line in attribution.md
vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags
### python3 scripts/skilly_check.py vet mattpocock-skills
licence: pass. LICENSE: permissive. Keep its text and copyright line in attribution.md
vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags
### python3 scripts/skilly_check.py vet anthropics-skills
G1 fetched at run time: skills/claude-api/LICENSE.txt:4
G1 fetched at run time: skills/claude-api/LICENSE.txt:196
G1 fetched at run time: skills/claude-api/shared/evals/report/runner-scaffold.mjs:23
G1 fetched at run time: skills/claude-api/shared/evals/report/runner-scaffold.mjs:478
G1 fetched at run time: skills/claude-api/shared/evals/report/runner-scaffold.mjs:481
G1 fetched at run time: skills/claude-api/shared/evals/report/runner-scaffold.mjs:486
licence: stop. skills/claude-api/LICENSE.txt: restricted (non-commercial, no changes, source-available or proprietary). The owner decides
vet: FAIL (a key, a piped download or the licence)
### python3 scripts/skilly_check.py vet swyxio-skills
licence: pass. LICENSE: permissive. Keep its text and copyright line in attribution.md
vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags
### python3 scripts/skilly_check.py vet trailofbits-skills
G1 fetched at run time: plugins/property-based-testing/skills/property-based-testing/assets/trail-of-bits-mark.svg:1
G1 fetched at run time: plugins/property-based-testing/skills/property-based-testing/references/libraries.md:77
licence: stop. LICENSE: restricted (non-commercial, no changes, source-available or proprietary). The owner decides
vet: FAIL (a key, a piped download or the licence)
### python3 scripts/skilly_check.py vet mbj-mutant
G1 fetched at run time: LICENSE:119
G1 fetched at run time: LICENSE:228
licence: stop. LICENSE: restricted (non-commercial, no changes, source-available or proprietary). The owner decides
vet: FAIL (a key, a piped download or the licence)
### python3 scripts/skilly_check.py vet front-end-checklist
G1 fetched at run time: skills/mutation-testing/SKILL.md:10
G1 fetched at run time: skills/mutation-testing/SKILL.md:45
G1 fetched at run time: skills/mutation-testing/references/rule.md:187
licence: pass. LICENSE: permissive. Keep its text and copyright line in attribution.md
vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags
### python3 scripts/skilly_check.py vet ai-devkit
G1 fetched at run time: LICENSE:3
G1 fetched at run time: LICENSE:195
G1 fetched at run time: skills/tdd/SKILL.md:66
licence: stop. LICENSE: restricted (non-commercial, no changes, source-available or proprietary). The owner decides
vet: FAIL (a key, a piped download or the licence)
### python3 scripts/skilly_check.py vet shelpuk-tdd
G1 fetched at run time: README.md:3 (and 16 more README.md lines: 10, 11, 12, 20 to 23, 55, 63, 65, 69, 90 to 92, 110, 115)
licence: pass. LICENSE: permissive. Keep its text and copyright line in attribution.md
vet: nothing fails by pattern. Read every hit above in its file, then the ten red flags
```

## Every hit, read in its file

- anthropics-skills LICENSE.txt:4 and :196: the Apache licence's own links. runner-scaffold.mjs:23, :478, :481, :486: comments and a string replace about model names ending in `-latest`, not a fetch. The script is not kept.
- trailofbits-skills: the SVG's namespace link and a tutorials link in libraries.md. Not kept (ideas only).
- mbj-mutant LICENSE:119 and :228: links in the EULA. Not kept (ideas only).
- front-end-checklist SKILL.md:10, :45 and rule.md:187: links to the checklist's own rule page. The kept part is one idea, no text.
- ai-devkit LICENSE:3, :195: the Apache licence's links. SKILL.md:66: an instruction to run `npx ai-devkit@latest memory store`, a fetch at run time (red flag 1). Dropped.
- shelpuk-tdd README.md: links to the vendor's site and to three outside tools, and an install line for its own skill. Nothing kept.

## The licence lines, read

- MIT, read in each LICENSE: superpowers (Copyright (c) 2025 Jesse Vincent), mattpocock-skills (Copyright (c) 2026 Matt Pocock), swyxio-skills (Copyright (c) 2026 Shawn Wang (swyx)), front-end-checklist (Copyright (c) 2017-2026 David Dias), shelpuk-tdd (Copyright (c) 2026 Shelpuk AI Technology Consulting).
- Apache-2.0, read in the file: anthropics-skills (skills/claude-api/LICENSE.txt) and ai-devkit. `check vet` classes both stop because the licence's appendix sentence "you may not use this file except in compliance with the License" matches its restricted pattern. That is a fault in the pattern (the same one the code baseline found), not in the licence. A stop is the owner's to lift, so both were used for ideas only and no text was adapted from them.
- CC BY-SA 4.0 (trailofbits-skills): share-alike, not on the adapt list for this ticket; ideas only. `check vet` classes it stop for the same pattern reason; adapt.md's table would class it warn.
- A commercial end-user licence agreement (mbj-mutant): stop; ideas only.

## Ten red flags, for the parts adapted

Only text ideas were adapted, from the five MIT sources; no script, hook, installer or command from any source is kept. In those parts: no fetch at run time, no key, no piped download, no outside URL call, no credential request, no memory or identity read, no eval or obfuscation, no system change, no frontmatter hooks, no text that adds permissions, recipients or tasks.
