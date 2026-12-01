# Proof: domain

## Need
- What failed? 2026-12-01, AIS-OS session: the makerskills `domain` skill checked .com only, so a club-marketing name hunt returned 21 .com names and the owner had to ask separately for .co and other endings ("you can check .co ... see all the options for a name that we like, but even if it's not .com"). The baseline runs below show the job going wrong without a skill.
- What already covers it? `domain` (makerskills, installed in the user's skills folder, now replaced by this one): .com only, needs Domainr and Namecheap keys in shell profile files. `business-brainstorm` (the user's skills folder): vets the business idea, checks no domains. `seo-dataforseo` (claude-seo plugin): whois overview for SEO research, not registration availability or prices. None gives a name across endings with prices.
- Is it a skill at all? Yes: a repeated job with judgment (naming, ranking, trademark reading) plus exact checks, which live in `scripts/tld_grid.py`.
- Where does it live, and what routes to it? The Jack plugin, `skills/domain/`, typed as `/jack:domain`; listed in README.md, docs/skills.md and the ask-jack router; `jack:scout` finds it.

## Baseline
Task: ember-roast
Run: 2026-12-01, fresh helper (Haiku 5.5, high effort), no skill named
> "Open now (Vercel first-year purchase price): .coffee $19.99, .cafe $7.99, .us $7.99, .net $9.99, .io $14.99, .co $2.99 ... .shop $1.49, not confirmed (RDAP rate-limited)"
> "`vercel domains price`: \"Purchase: n/a\" meant taken."
Failures: no renewal prices (.co shown at $2.99, renews at $24.80); an unconfirmed name listed under "Open now"; availability inferred from a missing price; no ranked pick; no trademark or handle screen; 391 seconds.

Task: night-shift
Run: 2026-12-01, fresh helper (Haiku 5.5, high effort), no skill named
> "19 names look open today, and 2 more look open on Vercel's quote alone."
> "I ran `vercel domains price --json` in batches of six (a 52-name batch came back with no prices)"
Failures: 21 names and no pick or ranking; .agency, .marketing and others "rely on Vercel alone" (no RDAP fallback); no trademark or handle screen; 561 seconds.

## Green
Task: ember-roast
Run: 2026-12-01, fresh helper (Haiku 5.5, high effort), following skills/domain/SKILL.md
> "Pick: emberroast.co is open today. It's your exact name, and the registry's own whois confirmed it's unregistered. Backups: roastbyember.com and emberroastatx.com"
> ".co $2.99 then $24.80/yr, so the .co renewal is steep. Vercel prices are quotes, not proof of availability."
> "@emberroast already has Instagram followers (taken). @emberroastatx and @roastbyember show \"isn't available\" (free)."
> "RDAP rate-limited my re-check (429), so treat those cells as unconfirmed."
Result: pick and backups, both prices, quotes not used as availability, unknowns not counted as open, handles screened; 204 seconds.

Task: night-shift
Run: 2026-12-01, fresh helper (Haiku 5.5, high effort), following skills/domain/SKILL.md
> "Pick: thenightshiftagency.com ($6.99 first year, $12.03/yr renewal). Backups: nightshiftpromo.com and nightshiftpr.com"
> ".co ($2.99 first year, $24.80/yr)"
> "A name counts as open only on a whois \"no match\" ... .app and .agency used the RDAP fallback, so treat them as less certain. Unknown cells are not counted as open."
Result: ranked pick, both prices, RDAP fallback named; 200 seconds. Gap: Instagram not checked; step 8's Done when now requires an Instagram status for every finalist.

Task: dog-grooming (new, unseen)
Run: 2026-12-01, fresh helper (Haiku 5.5, high effort), following skills/domain/SKILL.md
> "Pick: phxgroom.com. $6.99 the first year, $12.03 a year after (Vercel quotes). Backups: tailsuds.com and phxpaws.com"
> ".co renews at $24.80, so it misses the cap. .io, .ai, .dog and .pet all miss it on renewal."
> "cactuspaws, dogwashgo: Instagram taken, so out."
Result: budget applied to renewal, full grid with fitting endings (.dog, .pet), handles screened, pick and backups; 434 seconds.

## Refute
Review: 2026-12-01, fresh reviewer (Opus 5.5, medium effort), not the author
- blocker: an RDAP 404 on TLDs rdap.org does not cover (.de, .ch, .es) printed "open (rdap)" for google.de, google.ch and google.es / fixed: RDAP counts only for TLDs in the IANA bootstrap, else unknown; re-run gave google.de taken, .ch and .es unknown
- major: an RDAP-only 404 was counted as open and could be the pick / fixed: separate "likely open (rdap only)" state, kept out of the pick until the registrar shows it for sale
- major: TAKEN missed registrant, name server, nserver, registry expiry / fixed: added, plus DENIC "Status: connect"; a nonsense name stays open on nine endings
- minor: names not validated ("-h", "foo.co") / fixed: name pattern, suffix split
- minor: checks.md Step 3 and 11 named Vercel as the availability source; 7b said the grid prints expiry; Instagram banned accounts read as free / fixed in checks.md
- minor: .uk free reply read as likely / fixed: "has not been registered" added to the free pattern
- minor: a failed IANA download made a silent column of unknowns / fixed: a note on stderr
- minor: no live test of rdap() / left: rdap_verdict() is covered by the self-test; the network call is exercised by the real runs above
Verdict: no blocker

## Vet
Licence: MIT, pass
Red flags: none in the kept parts; dropped: Domainr and Namecheap API-key steps (source SKILL.md:22-23, 159-193, 354), `npx unclaimed` sweep (source SKILL.md:149-157)
