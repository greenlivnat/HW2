"""Build references.bib from the "## מקורות לפרק" lists in chapters/*.txt (the TXT files stay
the source of truth). Keys are the source IDs (S-chXX-NN), so [S-chXX-NN] in the text maps to
\\cite{S-chXX-NN}. Output: references.bib (IEEE style is applied by biblatex at compile time).
Run from the project root:  python scripts/make_bib.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINE = re.compile(r"^- \[(S-ch\d\d-\d\d)\] (.*)$")
YEAR = re.compile(r"^(?P<auth>.*?)\s\((?P<year>n\.d\.|\d{4}[a-z]?)(?P<extra>[^)]*)\)\.\s(?P<rest>.*)$")
URL = re.compile(r"https?://[^\s)]+")
HEBREW = re.compile(r"[֐-׿]")
# Hebrew annotations in the chapter source lists, rendered in English in the IEEE bibliography
# (v1.0 printed them inside English entries, e.g. "(דף מידע)" in [60]; D-m5b-06, M8)
HEBREW_NOTES = {
    "עמוד ": "page ",
    "עודכן ": "updated ",
    "(גרסת HTML, v7)": "(HTML version, v7)",
    "(עמוד הדוח)": "(report page)",
    "(דף מידע)": "(information page)",
}


ABBREV = {"v", "vs", "pp", "p", "No", "no", "Inc", "Ltd", "Co", "vol", "Vol", "ed", "eds", "St", "et", "al"}


def split_title(rest):
    # The title ends at the first ". " outside parentheses that does not close a section number
    # such as "3.4.", an initial such as "J." or an abbreviation such as "v." / "pp." (M8, F-02:
    # v1.0 printed the title "Mata v" and cut [53] at "pp,").
    depth = 0
    for i, ch in enumerate(rest):
        depth += (ch == "(") - (ch == ")")
        if ch != "." or depth or rest[i + 1: i + 2] not in (" ",):
            continue
        tok = re.split(r"[\s(]", rest[:i])[-1]
        if re.fullmatch(r"[\d.]+", tok) or re.fullmatch(r"[A-Z]", tok) or tok in ABBREV:
            continue
        return rest[:i].strip(), rest[i + 1:].strip()
    return rest.strip().rstrip("."), ""


def bib_authors(a):
    a = a.strip()
    # corporate author: no "Last, I." pair. "U.S. Copyright Office." has initials but no comma
    # and was split into the person "U. C. Office" in v1.0 (M8, F-02)
    if not re.search(r"\b[A-Z]\.", a) or "," not in a:
        return "{" + a.rstrip(".").strip() + "}"
    a = re.sub(r",?\s*et al\.?$", ", others", a)
    a = re.sub(r",?\s*&\s*", ", ", a)
    parts = [p.strip() for p in a.split(",") if p.strip()]
    names, i = [], 0
    while i < len(parts):
        if parts[i] == "others":
            names.append("others"); i += 1; continue
        last = parts[i]; first = parts[i + 1] if i + 1 < len(parts) else ""
        names.append(f"{last}, {first}".strip(", ")); i += 2
    return " and ".join(names)


def english_notes(text):
    """Render the Hebrew annotations of the source lists in English, longest key first."""
    for he, en in sorted(HEBREW_NOTES.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(he, en)
    return text


def esc(s):
    return (s.replace("\\", "").replace("&", r"\&").replace("%", r"\%")
             .replace("#", r"\#").replace("_", r"\_"))


def entry(key, text):
    m = re.search(r"\s*\(([^()]*[֐-׿][^()]*)\)\s*$", text)   # Hebrew remark at the end
    if m:
        text = text[: m.start()]
    urls = URL.findall(text)
    text_wo = re.sub(r"\(PDF:\s*\)", "", URL.sub("", text)).strip().rstrip(".").strip()
    fields = {}
    y = YEAR.match(text_wo)
    corp = re.match(r"^([A-Z][A-Za-z\-]*[A-Z])\.\s(.*)$", text_wo)   # "EU-OSHA. Title..." (no year)
    if y:
        fields["author"] = bib_authors(y["auth"])
        extra = y["extra"].strip(", ;")
        if y["year"] == "n.d.":
            fields["note"] = "n.d."
        elif y["extra"].startswith(("–", "-")):          # a year range "2024–2025" stays whole (M8)
            fields["year"] = y["year"] + "–" + extra.lstrip("–-")
            extra = ""
        else:
            fields["year"] = y["year"]
        if extra:
            fields["note"] = extra
        title, venue = split_title(y["rest"])
    elif corp:                                          # corporate author without a year (M8, F-02)
        fields["author"] = "{" + corp[1] + "}"
        fields["note"] = "n.d."
        title, venue = split_title(corp[2])
    else:
        title, venue = split_title(text_wo)
    title = re.sub(r'"([^"]*)"', "“\\1”", title)       # English quotes, not reversed (F-02)
    venue = re.sub(r'"([^"]*)"', "“\\1”", venue)
    fields["title"] = "{" + esc(title) + "}"
    if venue:
        fields["howpublished"] = esc(venue.rstrip(". "))
    doi = [u.rstrip(".") for u in urls if "doi.org/" in u]
    if doi:
        fields["doi"] = doi[0].split("doi.org/")[1]
    other = [u.rstrip(".") for u in urls if "doi.org/" not in u]
    if other:
        fields["url"] = other[-1]          # a trailing "(PDF: ...)" link is the full text
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields.items() if v)
    return f"@misc{{{key},\n{body}\n}}\n"


def collect():
    refs = {}
    for f in sorted((ROOT / "chapters").glob("chapter_*.txt")):
        t = f.read_text(encoding="utf-8")
        for line in t.partition("## מקורות לפרק")[2].splitlines():
            m = LINE.match(line.strip())
            if m:
                refs.setdefault(m[1], m[2])
    return refs


def main():
    refs = collect()
    out = "% Generated by scripts/make_bib.py from chapters/*.txt. Do not edit by hand.\n\n"
    out += "\n".join(entry(k, v) for k, v in sorted(refs.items()))
    out = english_notes(out)
    left = sorted({l.strip() for l in out.splitlines() if HEBREW.search(l)})
    if left:   # the IEEE list is English: an untranslated Hebrew note must stop the build (M8)
        raise SystemExit("Hebrew left in references.bib; add it to HEBREW_NOTES:\n  " + "\n  ".join(left))
    (ROOT / "references.bib").write_text(out, encoding="utf-8")
    print(f"references.bib: {len(refs)} entries")


if __name__ == "__main__":
    main()
