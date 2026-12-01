# Checks: the commands behind each step

Kept from the source skill (see `attribution.md`); read the section a step in `SKILL.md` names. `scripts/tld_grid.py` replaces the hand loops for the availability grid.

## Step 3: Primary availability check (Vercel CLI)

In this skill `scripts/tld_grid.py` is the availability source (`SKILL.md`, steps 4 and 5); `vercel domains check` is a cross-check, and a Vercel price is a quote, not proof.

Use `vercel domains check` for availability and `vercel domains price` for registrar quotes. Loop candidates:

```bash
for domain in candidate1.com candidate2.com candidate3.com; do
  echo -n "$domain: "
  vercel domains check "$domain" 2>&1 | grep -E "available|not available|Error" || echo "checking..."
done
```

For pricing on the candidates that came back available:

```bash
vercel domains price candidate1.com candidate2.com candidate3.com
```

For a single deeper check on a taken domain (registrar status, expiration, nameservers if the domain is already Vercel-managed):

```bash
vercel domains inspect candidate.com
```

**TLD reliability**: Vercel CLI is rock-solid for `.com` and most gTLDs, but returns errors for `.ai`, `.dev`, `.io`, `.app` (Vercel doesn't sell those registrar-side). Skip Step 3 for non-.com candidates and go straight to Step 4.

## Step 4: Cross-check with `whois`

Ground truth for registration status. **Query the right server per TLD** , pinning `-h whois.verisign-grs.com` to a non-.com produces silent false negatives.

**Classification order matters** (stolen from [unclaimed](https://github.com/iannuttall/unclaimed)): check for REGISTERED signals *first*, then available signals. A parked domain's whois/lander can contain "this domain is available for sale" , grepping for "available" first turns a taken name into a false positive. And **reserved ≠ available**: "is reserved", "not available for registration", "blocked for registration" all mean taken, even though RDAP often 404s these names.

- Registered signals: `creation date`, `registrar:`, `registry expiry`, `registrant`, `name server`
- Reserved signals (treat as taken): `is reserved`, `reserved by`, `not available for registration`, `blocked for registration`
- Available signals: `no match`, `not found`, `no entries found`, `no object found`, `not registered`, `available for registration`

**`.com` / `.net`** , Verisign:

```bash
for domain in candidate1.com candidate2.com; do
  result=$(whois -h whois.verisign-grs.com "$domain" 2>&1)
  if echo "$result" | grep -qiE "registrar:|creation date"; then
    expiry=$(echo "$result" | grep -i "registry expiry" | head -1 | sed 's/.*: //')
    echo "$domain → TAKEN (expires $expiry)"
  elif echo "$result" | grep -qiE "is reserved|reserved by|not available for registration|blocked for registration"; then
    echo "$domain → RESERVED (not registrable)"
  elif echo "$result" | grep -qi "no match"; then
    echo "$domain → AVAILABLE"
  else
    echo "$domain → UNKNOWN (do not treat as available)"
  fi
done
```

**Any other TLD** , don't hardcode servers; ask IANA for the authoritative whois host, then query it (`whois.nic.<tld>` is the fallback convention):

```bash
tld=ai
server=$(whois -h whois.iana.org "$tld" 2>/dev/null | grep -i "^whois:" | awk '{print $2}')
server=${server:-whois.nic.$tld}
whois -h "$server" candidate.$tld
```

Caveat: some registries have no port-43 whois at all (Google's `.dev`/`.app`/`.page` , IANA lists nothing and `whois.nic.dev` doesn't resolve). For those, RDAP below IS the ground truth.

**RDAP for `.dev` / `.app` / `.io` and other modern TLDs** , JSON-native, cleaner than whois when the TLD supports it:

```bash
UA="domain-skill/0.1 (availability check)"
for domain in candidate.dev candidate.app; do
  code=$(curl -sL -o /dev/null -w "%{http_code}" -A "$UA" "https://rdap.org/domain/$domain")
  case "$code" in
    404) echo "$domain → probably available (confirm via whois , see caveat)" ;;
    200) echo "$domain → TAKEN" ;;
    429) echo "$domain → rate-limited, sleep + retry" ;;
    *)   echo "$domain → UNKNOWN (do not treat as available)" ;;
  esac
  sleep 1  # rdap.org rate-limits aggressively
done
```

**RDAP gotchas** (all verified by the unclaimed project):
- **Always send a User-Agent** , rdap.org (and some registry servers) 403 bare requests, and a 403 read naively looks like "not 404 = taken."
- **404 ≠ proof of availability.** Registry-reserved, blocked, and premium-unsold names also 404 on RDAP. Before reporting a name available on RDAP evidence alone, confirm with a whois query (Step 4 above) , if whois says reserved, it's taken.
- **rdap.org only routes TLDs in the IANA bootstrap** (`https://data.iana.org/rdap/dns.json`). For a TLD outside it, an rdap.org 404 is meaningless , fall back to whois. Two useful direct endpoints not in the bootstrap: `.io` → `https://rdap.identitydigital.services/rdap/domain/<domain>`, `.so` → `https://rdap.nic.so/domain/<domain>`.
- A 200 body includes `events[]` , the `expiration` eventDate feeds the drop-watch in Step 7b.

**Reading the results:**
- `No match` / `no object found` / RDAP 404 (whois-confirmed) = unregistered, available
- `Registrar: <name>` / RDAP 200 = taken, check the aftermarket
- Timeout / rate-limit / weird output = **UNKNOWN , never bucket as available.** Retry later instead.

## Step 7: Aftermarket sweep for taken candidates

**Don't try to scrape marketplaces.** All verified failing:
- `curl` (even with realistic User-Agent) → HugeDomains 403, GoDaddy Akamai access-denied
- Plain fetch (e.g. a plain fetch) → Cloudflare 403 across the board
- `dev-browser` skill with real Chromium → Cloudflare fingerprints Playwright automation flags, serves challenge pages. Bypassing needs `playwright-extra` + stealth plugin (flaky) or pre-warmed browser profile with human-solved captcha (not worth it for a domain hunt)
- `domainr.com` public web → IP-rate-limited
- `rdap.org` → registration status only, no aftermarket pricing

**What works**: compose marketplace URLs and have the user click. ~30 seconds per domain, 100% reliable. For every "taken" candidate the user is still curious about, output:

```
namedyoulove.com , TAKEN (Registrar: GoDaddy)
Aftermarket pricing , click to verify:
  HugeDomains: https://www.hugedomains.com/domain-profile.cfm?d=namedyoulove&e=com
  Afternic:    https://www.afternic.com/domain/namedyoulove.com
  Sedo:        https://sedo.com/search/searchresult.php4?keyword=namedyoulove.com
  Dan/GoDaddy: https://dan.com/buy-domain/namedyoulove.com
```

**Laura's HugeDomains note**: she got Paperbell.com from HugeDomains for $1,795 and recommends them as the best aftermarket starting point , "a ton of great .com's available for less than $1k." Always check HugeDomains first on taken candidates.

### Step 7a: Liveness probe: is anything actually on the taken domain?

You can't scrape the marketplaces, but you CAN fetch the taken domain itself , and its lander usually tells you where it's for sale. A taken name with no real site is also the best negotiation/outreach lead: the owner isn't using it.

```bash
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
for domain in taken1.com taken2.com; do
  body=$(curl -sL --max-time 6 -A "$UA" "https://$domain/" 2>/dev/null | head -c 16384)
  [ -z "$body" ] && body=$(curl -sL --max-time 6 -A "$UA" "http://$domain/" 2>/dev/null | head -c 16384)
  final=$(curl -sIL --max-time 6 -A "$UA" -o /dev/null -w '%{url_effective}' "https://$domain/" 2>/dev/null)
  hay="$final
$body"
  if [ -z "$body" ]; then
    echo "$domain → NONE (no DNS / dead server , best outreach lead)"
  elif echo "$hay" | grep -qiE "sedoparking|bodis\.com|parkingcrew|afternic|dan\.com|hugedomains|buy this domain|domain (name )?is for sale|domain for sale|buy now for|parked free|this web page is parked|domain has expired"; then
    marker=$(echo "$hay" | grep -oiE "sedoparking|afternic|dan\.com|hugedomains|for sale" | head -1)
    echo "$domain → PARKED ($marker , for-sale lead, note which marketplace)"
  else
    echo "$domain → LIVE (real site, owner is using it , long shot)"
  fi
done
```

(The final-URL check matters: many parked domains redirect straight to their marketplace host , e.g. landing on hugedomains.com tells you where to buy even if the lander body is JS.)

Classify each taken candidate:
- **NONE** (no DNS / connection refused) → strongest lead. Owner is squatting passively , whois-contact outreach or marketplace lowball.
- **PARKED** → for sale. The marker/redirect host tells you which marketplace to open from the Step 7 links (a HugeDomains lander = buy via HugeDomains, and the first 16KB often shows the asking price , no scraping fight needed).
- **LIVE** → in use. Drop unless the user really wants it.

Only probe taken candidates the user still cares about , it's one live request per domain.

### Step 7b: Drop-watch: taken but expiring soon

For taken candidates, get the expiry date from the registry's whois (`tld_grid.py` does not print it). gTLD post-expiry lifecycle: auto-renew grace (≤45d) → redemption (30d) → pending delete (5d), so a lapsed name drops back to the pool **~75–80 days after expiry**. Most names just get renewed , but if a candidate is NONE/PARKED *and* expiry already passed, it may genuinely be dropping:

```bash
whois -h whois.verisign-grs.com candidate.com | grep -iE "expiry|domain status"
```

- Status `redemptionPeriod` or `pendingDelete` = the owner let it lapse. Estimate drop ≈ expiry + 80 days; put a backorder in at DropCatch/SnapNames (~$59–79, pay only on catch) rather than negotiating.
- Recently-expired + parked-with-"domain has expired"-lander = same story.
- This is an "if abandoned" estimate, not a promise , recheck weekly as the date approaches.

## Step 9: Negotiate on aftermarket listings

When a candidate is listed:
- Sticker price is rarely the floor. Try a lowball 30–50% below ask.
- HugeDomains + Afternic have "Make an offer" , use it.
- If Step 7a classified the domain PARKED or NONE and the owner isn't on a marketplace, look up whois contact + offer directly. A domain with no live site for years is a motivated-seller signal , lead with a modest concrete number, not "are you interested in selling."

## Step 10: NOW do the name research (not before!)

For top 3–5 candidates that survived availability + budget:
- Google the bare word , what else exists with it?
- Trademark check (USPTO) , see Step 10a
- Social handle availability , see Step 10b
- Say it out loud , spellable for someone on a phone call?

### Step 10a: USPTO trademark search via agent-browser

**What does NOT work** (verified , don't waste cycles):
- `curl` against tmsearch.uspto.gov → AWS WAF challenge, JS shell only, no data
- Plain fetch (e.g. a plain fetch) against tmsearch.uspto.gov → same WAF, empty SPA shell
- `curl` or plain fetch (e.g. a plain fetch) against Justia, Trademarkia, TrademarkElite → all 403
- USPTO Open Data Portal API → requires USPTO.gov account linked to ID.me (hard signup)
- Marker API / RapidAPI USPTO endpoints → require key signup

**What works**: drive the real USPTO Trademark Search SPA with `agent-browser`. Angular + Material components, but the input + Enter-to-submit pattern is reliable.

```bash
# Open + search
agent-browser open "https://tmsearch.uspto.gov/" --session tm
sleep 4
agent-browser fill "#searchbar" "<phrase to check>" --session tm
agent-browser press Enter --session tm
sleep 6

# Capture results
agent-browser screenshot /tmp/tm-<slug>.png --session tm
agent-browser eval "(()=>{const m=document.body.innerText.match(/([0-9,]+)\s+results?\s+for/i); return m?m[0]:'no count';})()" --session tm
```

Pass `eval` a plain single-quoted expression and parse in the shell: double-quoted JS holding `\n` or regex escapes dies with "SyntaxError: Unexpected token".

**Reading the result:**
- Total result count = USPTO's fuzzy/word search across the whole DB. Common words return tens of thousands , not a clearance signal on its own.
- **What matters**: scan first 5–10 visible mark names in the screenshot (or `snapshot -i | grep wordmark`). USPTO orders by relevance , an **exact-phrase match appears at the top**. If top hits are fragmentary ("MY KNOW", "KNOW MY" as separate marks), you almost certainly don't have a blocking exact-phrase registration.
- **Filter to "Live" only** in the sidebar to focus on actually-blocking marks (Dead/Cancelled don't matter for new applications).
- **Class matters**. A "GIFT ASSESSMENT" mark registered for gift-assessment services (USPTO classes 41 education, 42 SaaS, or 45 personal services) would block you. Same words in gift-baskets-class-35 might be okay.

**This is screening, not legal advice** , for any name you're seriously committing to, run past an IP lawyer or full clearance service (Cometrics/Corsearch).

```bash
agent-browser close --session tm
```

### Step 10b: Social handle availability

```bash
# X / Twitter (404 = available)
for handle in candidate1 candidate2; do
  code=$(curl -sL -o /dev/null -w "%{http_code}" -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36" "https://x.com/$handle" --max-time 10)
  echo "  @$handle → x.com $code"
done

# LinkedIn company page (404 = available)
for handle in candidate1 candidate2; do
  code=$(curl -sL -o /dev/null -w "%{http_code}" -A "Mozilla/5.0" "https://www.linkedin.com/company/$handle" --max-time 10)
  echo "  $handle → linkedin $code"
done
```

**Instagram is unreliable from script** , IG returns 200 for any URL (SPA shell loads even for non-existent handles, "isn't available" message renders client-side). Give the user a click-through:

```
Instagram: https://instagram.com/<handle>
```

30 seconds of manual click beats fighting the IG SPA detection. "Isn't available" also shows for banned or deactivated accounts, whose handles stay locked: call it free only after trying to claim it.

**When agent-browser is present** (`which agent-browser`), the rendered page settles it with no login (checked 2026-12-01 on a real account and a nonsense one):

```bash
agent-browser open "https://www.instagram.com/<handle>/" --session ig
sleep 6
agent-browser eval 'document.body.innerText.slice(0,600)' --session ig
# "isn't available" = free; "followers" = taken; neither = UNKNOWN
agent-browser close --session ig
```

## Step 11: Buy it

When the user picks a winner that's directly available, buy at Vercel, whose quote `tld_grid.py --price` showed:

```bash
# Vercel
vercel domains buy <domain>.com

```

Vercel is one command and keeps DNS in the same dashboard as deploys. Auto-renew is on by default.

**Confirm with the user before running , this charges real money.**

For aftermarket purchases: buy through the marketplace directly (HugeDomains/Afternic/Sedo all handle escrow). Then transfer or point nameservers to Vercel after transfer completes.

