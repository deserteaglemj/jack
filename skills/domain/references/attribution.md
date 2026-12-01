# Attribution
Source: https://github.com/coreyhaines31/makerskills/blob/main/skills/domain/SKILL.md
Repository: https://github.com/coreyhaines31/makerskills
Author: Corey Haines
Commit: 402942cc80d7cf8d51b500e431f9177e4b7160bc
Licence: MIT, https://github.com/coreyhaines31/makerskills/blob/main/LICENSE
Adapted: 2026-12-01

## Kept verbatim
- The work-backwards method (Laura Roeder), the budget anchors, the naming preference order and prefix and suffix lists.
- Step 3 (Vercel check and price), Step 4 (whois per TLD, classification order, RDAP gotchas), Step 7, 7a, 7b (aftermarket links, liveness probe, drop-watch), Step 9 (negotiate), Step 10, 10a, 10b (USPTO via agent-browser, handles), Step 11 (Vercel buy) in `checks.md`, with em dashes swapped for commas.
- The rules: three states, budget filter, no marketplace scraping, USPTO is not clearance, never buy without "buy it".

## Adapted (theirs, ours)
- .com only by default; .com and .co for every name, then a full grid of endings for the names worth keeping.
- Hand-written whois loops; `scripts/tld_grid.py`, which does the same classification across any TLD with RDAP fallback and Vercel prices.
- One 381-line SKILL.md; a 79-line SKILL.md that routes to `references/checks.md` (Jack's 150-line cap).
- First-year price only; first-year and renewal price on every open domain.
- Instagram by link only; by rendered page when agent-browser is present (verified 2026-12-01).

## Added
- `scripts/tld_grid.py` with `--self-test`.
- The Endings section and steps 4, 5 and 9 (grid passes and a ranked pick).
- The agent-browser `eval` quoting note in Step 10a (Jack pitfall, 2026-12-01).

## Dropped (and why)
- Domainr and Namecheap checks (source Steps 5 and 6, Step 0 rows, Namecheap buy): they need API keys kept in shell profile files, which this setup keeps out of files (red flag 5, SKILL.md:22-23, 161-191, 354).
- `npx unclaimed` bulk sweeps (source SKILL.md:149-157): code fetched at run time (red flag 1).
- "Composes with" (toolify, skillify): skills not on this machine.

## Licence text
MIT License

Copyright (c) 2026 Corey Haines

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Upgrade path
Compare the source's newest commit with the one above; when it differs, run adapt again on the same source.
