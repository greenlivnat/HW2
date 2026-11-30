"""Deterministic citation audit: cited keys vs references.bib, and every DOI vs Crossref."""
import json, re, sys, time, urllib.request, unicodedata
from pathlib import Path

ROOT = Path(sys.argv[1])
bib = (ROOT / "references.bib").read_text(encoding="utf-8")
entries = {}
for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", bib, re.S):
    fields = dict((k.lower(), v.strip()) for k, v in re.findall(r"^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", m[3], re.M))
    entries[m[2].strip()] = fields

cited = set()
for f in sorted((ROOT / "latex" / "chapters").glob("*.tex")):
    for c in re.findall(r"\\cite\{([^}]*)\}", f.read_text(encoding="utf-8")):
        cited.update(k.strip() for k in c.split(","))
print(f"bib entries: {len(entries)}; distinct cited keys: {len(cited)}")
print("cited but undefined:", sorted(cited - entries.keys()) or "none")
print("defined but uncited:", sorted(entries.keys() - cited) or "none")

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").lower()
    s = re.sub(r"[{}\\$]", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

rows = []
for key in sorted(entries):
    e = entries[key]
    doi = e.get("doi")
    if not doi:
        rows.append((key, "no DOI", "", "")); continue
    try:
        req = urllib.request.Request(f"https://api.crossref.org/works/{doi}",
                                     headers={"User-Agent": "book-citation-audit/1.0"})
        msg = json.load(urllib.request.urlopen(req, timeout=30))["message"]
    except Exception as ex:
        rows.append((key, "CROSSREF ERROR", doi, str(ex)[:60])); continue
    ctitle = (msg.get("title") or [""])[0]
    cyear = None
    for k in ("published-print", "published-online", "issued"):
        if msg.get(k, {}).get("date-parts"):
            cyear = msg[k]["date-parts"][0][0]; break
    years = {p.get("date-parts", [[None]])[0][0] for k, p in msg.items() if k in ("published-print", "published-online", "issued") and isinstance(p, dict)}
    cfam = norm((msg.get("author") or [{}])[0].get("family", ""))
    btitle, byear, bauth = norm(e.get("title")), e.get("year", e.get("date", ""))[:4], norm(e.get("author", "").split(" and ")[0].split(",")[0])
    t_ok = norm(ctitle)[:40] == btitle[:40] or btitle[:30] in norm(ctitle) or norm(ctitle)[:30] in btitle
    y_ok = byear.isdigit() and int(byear) in years
    a_ok = (not cfam) or cfam in bauth or bauth in cfam
    status = "OK" if (t_ok and y_ok and a_ok) else "CHECK"
    detail = "" if status == "OK" else f"title_ok={t_ok} year bib={byear} crossref={sorted(y for y in years if y)} author bib={bauth!r} crossref={cfam!r} | {ctitle[:70]}"
    rows.append((key, status, doi, detail))
    time.sleep(0.3)

for r in rows:
    print(" | ".join(str(x) for x in r))
print("SUMMARY:", {s: sum(1 for r in rows if r[1] == s) for s in {r[1] for r in rows}})
