---
name: domain
description: "Finds the best domain names, then shows each one across every ending (.com, .co, .net, .io, .ai, .app and more) with first-year and renewal prices, aftermarket links, a trademark and handle screen, and a ranked pick. Type /jack:domain and what the business does."
disable-model-invocation: true
---

# Domain: find the best name, then every ending it can have

Goal: a short list of strong names, each shown with every ending (.com, .co and the rest) that is open today, its first-year and renewal price, and a trademark and handle screen on the finalists. Built on Laura Roeder's rule: **work backwards from what is actually available; don't fall in love with a name first.**

Command detail for each step is in `references/checks.md`; read the section a step names. `scripts/tld_grid.py` runs the availability grid (call it with `python3`).

## Endings

Every check covers **.com and .co** by default, because both read as a business address and .co is often open when .com is gone. For the names that survive, show the full grid: `com,co,net,io,ai,app` plus any ending that fits the business (`agency`, `studio`, `media`, `club` and so on). The user picks the ending; never drop a name only because its .com is taken.

## Steps

1. **Tools.** Check `which whois`, `vercel whoami` (for prices), and `which agent-browser` (for USPTO and Instagram). Say what is missing and what it skips; never install silently.
   Done when each tool is marked present or missing.

2. **Budget.** Ask what a great domain is worth on this project, unless it is already stated. Anchors: $0 = only unregistered names; $250 to $1k = aftermarket sweet spot (HugeDomains first); $1k to $2k = plenty of brandable options; $2k+ = premium. Filter every candidate to under budget before anyone falls in love with it.
   Done when the budget is a number.

3. **Brainstorm 20 to 40 names.** Ask what the business does and the feeling it should give. Prefer, in order:
   1. **Two real words mashed together** (Helpscout, ConvertKit, Paperbell): easy to spell, remember and search.
   2. **The bare word plus a qualifier** when the bare word is taken: prefixes `try`, `use`, `with`, `join`, `get`, `go`, `hey`, `the`; suffixes `co`, `hq`, `labs`, `ly`, `ify`, `app`; or a word for the trade (`agency`, `social`, `promo`, `pr`, `studio`, `media`). When the user loves a bare word, generate the whole grid of prefixes and suffixes in one go.
   3. **One real word, slightly changed** (Trello, Lyft).
   4. **Made-up sounds** only as a fallback: hard to remember.
   5. **Avoid common single objects** (Clubhouse, Spoke): ungoogleable, always taken, collide with other products.
   Watch for trademark collisions (`useslack.com` is still a brand violation) and long names that are hard to spell on a phone call. Show the numbered list before checking.
   Done when the list is numbered and shown.

4. **First pass: .com and .co for every name.**
   ```bash
   python3 scripts/tld_grid.py name1 name2 name3 --tlds com,co
   ```
   It asks the registry's own whois (server from IANA) and falls back to RDAP when a TLD has none. Each cell is **open** (the registry's whois says no match), **likely open (rdap only)** (an RDAP 404; reserved and premium names hide there too), **taken**, **reserved** or **unknown**. It prints a table and a JSON line of open and likely domains. **Unknown is never shown as open**: rerun it later. A Vercel price is a quote, not proof of availability.
   Done when every name has a .com and a .co cell.

5. **Full grid for the names worth keeping** (open on .com or .co, or one the user loves):
   ```bash
   python3 scripts/tld_grid.py name1 name2 --tlds com,co,net,io,ai,app,agency --price
   ```
   `--price` adds Vercel's first-year and renewal price to each open cell (it batches 6 at a time; bigger batches come back empty). Always show both prices: .co is about $3 the first year and about $25 a year after.
   A **likely** cell can go in the list, marked as likely, but is never the pick unless the registrar shows it for sale: `vercel domains check <domain>` (buys nothing) or the registrar's search page.
   Done when each kept name has a row across every ending, with both prices on every open or likely cell, or "no quote".

6. **Taken names the user still wants.** Aftermarket links, a liveness probe and drop-watch: `references/checks.md`, Step 7, 7a and 7b. Never scrape marketplaces: give HugeDomains, Afternic, Sedo and Dan links to click.
   Done when each such name is marked parked, live or no site, with its links.

7. **Bucket.** Open now (with first-year and renewal price); aftermarket under budget; dropping soon; outreach leads; drop (over budget or a live site).
   Done when every checked domain sits in one bucket.

8. **Screen the top 3 to 5 names** (not before: availability first).
   - Search the bare words: what else uses this name?
   - USPTO: `references/checks.md`, Step 10a. Search the exact name and its spaced phrase, all classes, and read the top live marks. An exact or near-exact live mark in the business's classes is a clash.
   - Handles: `references/checks.md`, Step 10b (X by status code; Instagram by rendered page when agent-browser is present, else a link to click).
   - Say it out loud: can someone spell it from a phone call?
   Done when each finalist has a trademark line, an X status, an Instagram status (from the rendered page, or "link only: agent-browser missing"; never left out, since Instagram is where most small businesses market), and a spoken-test note.

9. **Recommend.** One pick and two backups, ranked: passes every check, then shortest and easiest to say, then clearest fit to the business. Only **open** cells qualify (a likely one only after the registrar shows it for sale). For each: the exact domain and ending, both prices, and what was checked.
   Done when the pick and backups are named with their domains and prices.

10. **Buy only on "buy it".** `references/checks.md`, Step 11. Registering charges real money: confirm the domain and the price with the user first, every time.
    Done when the user has said "buy it" for a named domain, or nothing was bought.

## Rules

- **Three states, always.** A timeout, rate limit, 403 or odd output is unknown, never open.
- **Budget filter is not optional.** "But I love it" is exactly the trap.
- **Both prices or no price.** A first-year promo without the renewal misleads.
- **Never fight marketplace scraping.** Links to click beat a headless workaround.
- **USPTO screening is not legal clearance.** For a name you will commit to, an IP lawyer or a clearance service.
- **Nothing is bought, and no API key is set up, without the user's request.**

## Output

A table per kept name (endings across, prices in the cells), the buckets, the finalists' screening lines, then the pick and two backups. Offload long tables to a file when the reply would run past one screen.

Source: coreyhaines31/makerskills, skill domain, adapted 2026-12-01.
