#!/usr/bin/env python3
"""Availability grid: each name across each TLD, three states, optional Vercel price.

    python3 tld_grid.py nightshiftsocial linewrap --tlds com,co,net,io,ai,app [--price]
    python3 tld_grid.py --self-test

States: AVAILABLE (registry whois says no match), LIKELY (only an RDAP 404, for a TLD in the
IANA RDAP bootstrap), TAKEN, RESERVED, UNKNOWN. Only AVAILABLE counts as open; LIKELY needs a
checkout confirmation; UNKNOWN is never shown as open. Standard library only; needs the `whois` command, and `vercel` for --price.
"""
import json, re, subprocess, sys, time, urllib.error, urllib.request

DEFAULT_TLDS = "com,co,net,io,ai,app"
UA = "jack-domain/0.1 (availability check)"
# Registered signals first: a parked lander can say "available" (domain skill, Step 4).
TAKEN = re.compile(r"registrar:|creation date|registry domain id|registry expiry|registered on|registrant|name server|nserver:|domain status:\s*(client|server|ok|active)|^status:\s*connect", re.I | re.M)
RESERVED = re.compile(r"is reserved|reserved by|not available for registration|blocked for registration", re.I)
FREE = re.compile(r"no match|not found|no entries found|no object found|no data found|not registered|has not been registered|available for registration|status:\s*free", re.I)
_servers = {}
_bootstrap = None
NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")


def classify(text):
    if TAKEN.search(text):
        return "TAKEN"
    if RESERVED.search(text):
        return "RESERVED"
    if FREE.search(text):
        return "AVAILABLE"
    return "UNKNOWN"


def run(cmd, timeout=20):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.stdout + r.stderr  # vercel prints its quotes on stderr
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return ""


def whois_server(tld):
    if tld not in _servers:
        m = re.search(r"^whois:\s*(\S+)", run(["whois", "-h", "whois.iana.org", tld]), re.M)
        _servers[tld] = m.group(1) if m else ""
    return _servers[tld]


def rdap_tlds():
    global _bootstrap
    if _bootstrap is None:
        try:
            req = urllib.request.Request("https://data.iana.org/rdap/dns.json", headers={"User-Agent": UA})
            data = json.load(urllib.request.urlopen(req, timeout=15))
            _bootstrap = {t.lower() for entry in data["services"] for t in entry[0]}
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as e:
            print(f"note: IANA RDAP list unavailable ({e}); TLDs with no whois show unknown", file=sys.stderr)
            _bootstrap = set()
    return _bootstrap


def rdap_verdict(code, covered):
    """An RDAP 404 means something only for a TLD rdap.org routes; even then it can hide a
    reserved or premium name, so it is LIKELY, never AVAILABLE."""
    if not covered:
        return "UNKNOWN"
    return {200: "TAKEN", 404: "LIKELY"}.get(code, "UNKNOWN")


def rdap(domain):
    covered = domain.rsplit(".", 1)[1] in rdap_tlds()
    if not covered:
        return "UNKNOWN"
    req = urllib.request.Request(f"https://rdap.org/domain/{domain}", headers={"User-Agent": UA})
    for _ in range(2):
        try:
            urllib.request.urlopen(req, timeout=15)
            return rdap_verdict(200, covered)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(3)
                continue
            return rdap_verdict(e.code, covered)
        except (urllib.error.URLError, TimeoutError):
            return "UNKNOWN"
    return "UNKNOWN"


def status(domain):
    tld = domain.rsplit(".", 1)[1]
    server = "whois.verisign-grs.com" if tld in ("com", "net") else whois_server(tld)
    if server:
        state = classify(run(["whois", "-h", server, domain]))
        if state != "UNKNOWN":
            return state, "whois"
    return rdap(domain), "rdap"


def quote(domains):
    return run(["vercel", "domains", "price", *domains], timeout=60)


def prices(domains):
    out = {}
    for i in range(0, len(domains), 6):  # bigger batches came back empty (baseline B, 2026-12-01)
        batch = domains[i:i + 6]
        text = quote(batch)
        if "Registrar pricing for" not in text:  # one ending Vercel does not sell sinks the batch
            text = "".join(quote([d]) for d in batch)
        for block in re.split(r"Registrar pricing for ", text)[1:]:
            name = block.split()[0]
            buy = re.search(r"Purchase:\s*(\S+)", block)
            renew = re.search(r"Renewal:\s*(\S+)", block)
            out[name] = (buy.group(1) if buy else "?", renew.group(1) if renew else "?")
    return out


def self_test():
    assert classify("Registrar: GoDaddy.com, LLC\nCreation Date: 2001") == "TAKEN"
    assert classify("Domain is for sale, available for registration? Registrar: Sedo") == "TAKEN"
    assert classify('No match for "LINEWRAP.COM".') == "AVAILABLE"
    assert classify("Domain not found.") == "AVAILABLE"
    assert classify("This domain name has not been registered.") == "AVAILABLE"
    assert classify("This name is reserved by the registry") == "RESERVED"
    assert classify("connect: timed out") == "UNKNOWN"
    assert classify("Domain: google.de\nNserver: ns1.google.com\nStatus: connect") == "TAKEN"
    assert classify("Requests of this client are not permitted") == "UNKNOWN"
    assert rdap_verdict(404, covered=False) == "UNKNOWN"
    assert rdap_verdict(404, covered=True) == "LIKELY"
    assert rdap_verdict(200, covered=True) == "TAKEN"
    assert rdap_verdict(403, covered=True) == "UNKNOWN"
    assert NAME.match("nightshift") and not NAME.match("-h") and not NAME.match("foo.co")
    print("self-test ok")


def main(argv):
    if argv[:1] == ["--self-test"]:
        return self_test()
    tlds, want_price, names = DEFAULT_TLDS, False, []
    it = iter(argv)
    for a in it:
        if a == "--tlds":
            tlds = next(it, DEFAULT_TLDS)
        elif a == "--price":
            want_price = True
        else:
            name = a.lower().split(".")[0]  # "foo.co" and "foo.com" both mean the name "foo"
            if not NAME.match(name):
                sys.exit(f"not a domain name: {a}")
            names.append(name)
    if not names:
        sys.exit(__doc__)
    tld_list = [t.strip().lstrip(".") for t in tlds.split(",") if t.strip()]
    rows = {n: {t: status(f"{n}.{t}") for t in tld_list} for n in names}
    open_domains = [f"{n}.{t}" for n in names for t in tld_list if rows[n][t][0] == "AVAILABLE"]
    likely = [f"{n}.{t}" for n in names for t in tld_list if rows[n][t][0] == "LIKELY"]
    cost = prices(open_domains + likely) if want_price and (open_domains or likely) else {}
    print("| name | " + " | ".join("." + t for t in tld_list) + " |")
    print("|---|" + "---|" * len(tld_list))
    for n in names:
        cells = []
        for t in tld_list:
            state = rows[n][t][0]
            cell = {"AVAILABLE": "open", "LIKELY": "likely open (rdap only)", "TAKEN": "taken",
                    "RESERVED": "reserved", "UNKNOWN": "unknown"}[state]
            if f"{n}.{t}" in cost:
                cell += " {} then {}/yr".format(*cost[f"{n}.{t}"])
            elif want_price and state in ("AVAILABLE", "LIKELY"):
                cell += " no quote"
            cells.append(cell)
        print(f"| {n} | " + " | ".join(cells) + " |")
    print(json.dumps({"open": open_domains, "likely": likely}))


if __name__ == "__main__":
    main(sys.argv[1:])
