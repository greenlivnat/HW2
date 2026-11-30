"""Deterministic quality checks behind the qa-* skills (.claude/skills/qa-*/SKILL.md).

Usage (from the project root):
  python scripts/qa.py super            # all checks, writes agents/runs/qa/qa_report.md (+ .json)
  python scripts/qa.py bidi|table|code|img|typeset|infra|cls-version
  python scripts/qa.py code --rerun     # also re-runs the experiment into a temp dir and compares
Exit code: 0 = no FAIL, 1 = at least one FAIL. WARN items do not fail the run.
"""
import csv, json, re, subprocess, sys, tempfile, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "chapters"
LOG = ROOT / "main.log"
PDF = ROOT / "main.pdf"
MIN_PAGES = 25


class Report:
    def __init__(self, skill):
        self.skill, self.items = skill, []

    def add(self, status, check, detail=""):
        self.items.append({"skill": self.skill, "status": status, "check": check, "detail": detail})

    def ok(self, c, d=""): self.add("PASS", c, d)
    def warn(self, c, d=""): self.add("WARN", c, d)
    def fail(self, c, d=""): self.add("FAIL", c, d)


def txt_units():
    return sorted(p for p in CH.glob("*.txt"))


def body(p):
    return re.split(r"^## מקורות ל", p.read_text(encoding="utf-8"), flags=re.M)[0]


def run(cmd, **kw):
    # every external tool call is time-limited: an intermittent hang must fail, not block (IR-19)
    kw.setdefault("timeout", 240)
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", f"timed out after {kw['timeout']}s: {cmd[0]}")


# ------------------------------------------------------------------ qa-BiDi
def qa_bidi():
    r = Report("qa-BiDi")
    for p in txt_units():
        for n, line in enumerate(body(p).splitlines(), 1):
            if line.count("(") != line.count(")"):
                r.warn("unbalanced parentheses", f"{p.name}:{n}")
            if re.search(r"[\u0590-\u05FF]\([A-Za-z]|[A-Za-z]\)[\u0590-\u05FF]", line):
                r.warn("parenthesis glued between Hebrew and Latin", f"{p.name}:{n}")
    for f in (ROOT / "latex" / "figures").glob("*.tex"):
        t = f.read_text(encoding="utf-8")
        if "\\begin{tikzpicture}" in t and "bookdiagram" not in t:
            r.fail("TikZ figure outside bookdiagram (RTL wrapper)", f.name)
        if re.search(r"node[^;]*\\pardir", t):
            r.fail("\\pardir inside a TikZ node (IR-05)", f.name)
    cls = (ROOT / "latex" / "aibook.cls").read_text(encoding="utf-8")
    if "he/.style={execute at begin node={\\textdir TRT}}" in cls:
        r.ok("node direction rule in class", "he style sets \\textdir only")
    else:
        r.fail("node direction rule in class", "he style changed")
    fams = re.findall(r"\\newfontfamily\\(\w+)\[([^\]]*Script=Hebrew[^\]]*)\]", cls)
    nolig = [f for f, opts in fams if "Ligatures=NoCommon" not in opts]
    (r.ok if fams and not nolig else r.fail)("Hebrew font families without Latin ligatures (IR-10)", ", ".join(nolig) or f"{len(fams)} families")
    raw = [f.name for f in [ROOT / "main.tex", *(ROOT / "latex" / "chapters").glob("*.tex")]
           if "\\begin{tcolorbox}" in f.read_text(encoding="utf-8")]
    (r.ok if not raw else r.fail)("no raw tcolorbox outside the class wrappers (IR-11)", ", ".join(raw))
    base = re.search(r"aibook/base/\.style=\{([^}]*)", cls)
    (r.ok if base and "unbreakable" in base.group(1) else r.fail)("content boxes unbreakable (IR-09)")
    brk = re.findall(r"\\newenvironment\{(\w+)\}[^\n]*\n?[^\n]*[^n]breakable", cls)
    (r.ok if not brk else r.fail)("no breakable content boxes (IR-09, IR-15)", ", ".join(brk) or "none")
    # M8 regressions (v1.0.1)
    pen = all(re.search(rf"\\{p}penalty=10000", cls) for p in ("binop", "rel"))
    (r.ok if pen else r.fail)("inline math never split across RTL lines (D-m5b-03)", "\\binoppenalty, \\relpenalty = 10000")
    bib = (ROOT / "references.bib").read_text(encoding="utf-8")
    heb = sorted({l.strip()[:50] for l in bib.splitlines() if re.search(r"[֐-׿]", l)})
    (r.ok if not heb else r.fail)("no Hebrew inside the English IEEE bibliography (D-m5b-06)", "; ".join(heb[:3]))
    bare = []
    for p in txt_units():
        for n, line in enumerate(body(p).splitlines(), 1):
            for m in re.finditer(r'"[A-Za-z][^"֐-׿]*[?!.:]"', line):
                if not line[:m.start()].endswith("[LTR:"):
                    bare.append(f"{p.name}:{n} {m[0][:30]}")
    (r.ok if not bare else r.fail)("English quotation ending in punctuation is wrapped in [LTR:] (CR-04)", "; ".join(bare[:3]))
    if PDF.exists():
        t = run(["pdftotext", "-enc", "UTF-8", "-f", "9", "-l", "9", str(PDF), "-"]).stdout
        heb = len(re.findall(r"[\u0590-\u05FF]", t))
        (r.ok if heb > 200 else r.fail)("Hebrew text extractable from PDF (page 9)", f"{heb} Hebrew chars")
    return r


# ------------------------------------------------------------------ qa-table
def qa_table():
    r = Report("qa-table")
    for p in txt_units():
        t = body(p)
        ids = re.findall(r"^\[טבלה\s+(\d+)\.(\d+):", t, re.M)
        nums = [int(b) for a, b in ids]
        if nums and nums != list(range(1, len(nums) + 1)):
            r.fail("table numbers in order of appearance", f"{p.name}: {['.'.join(i) for i in ids]}")
        elif nums:
            r.ok("table numbers in order of appearance", f"{p.name}: {len(nums)} tables")
        for m in re.finditer(r"^\[טבלה[^\n]*\]\n(.*?)^\[/טבלה\]", t, re.M | re.S):
            rows = [x for x in m.group(1).splitlines() if x.strip() and not x.startswith("[ממתין")]
            cols = {len(x.split("|")) for x in rows}
            (r.ok if len(cols) == 1 else r.fail)("constant column count", f"{p.name}: {sorted(cols)}")
    # table 5.1 must equal the experiment CSV
    csvp = ROOT / "python" / "data" / "digits_accuracy.csv"
    t5 = (CH / "chapter_05.txt").read_text(encoding="utf-8")
    m = re.search(r"^\[טבלה 5\.\d+: דיוק אימון[^\n]*\]\n(.*?)^\[/טבלה\]", t5, re.M | re.S)
    if m and csvp.exists():
        data = {int(row["epoch"]): row for row in csv.DictReader(csvp.open(encoding="utf-8"))}
        bad, n = [], 0
        for line in m.group(1).splitlines()[1:]:
            cells = [c.strip() for c in line.split("|")]
            if len(cells) != 3 or not cells[0].isdigit():
                bad.append(line[:40]); continue
            e, tr, te = int(cells[0]), float(cells[1]), float(cells[2])
            n += 1
            if abs(tr - float(data[e]["train_accuracy"])) > 5e-4 or abs(te - float(data[e]["test_accuracy"])) > 5e-4:
                bad.append(f"epoch {e}")
        (r.ok if not bad and n else r.fail)("experiment table matches CSV", f"{n} rows; mismatches: {bad}")
    return r


# ------------------------------------------------------------------ qa-code
def experiment_data_agrees(rows, summary, epochs):
    parsed = [
        {"epoch": int(row["epoch"]),
         **{key: float(row[key]) for key in ("train_accuracy", "test_accuracy", "train_loss")}}
        for row in rows
    ]
    if not parsed or [row["epoch"] for row in parsed] != list(range(1, epochs + 1)):
        return False
    gaps = [row["train_accuracy"] - row["test_accuracy"] for row in parsed]
    best = max(parsed, key=lambda row: (row["test_accuracy"], -row["epoch"]))
    return (
        parsed[-1] == summary["final_epoch"]
        and best == summary["max_test_accuracy"]
        and round(gaps[-1], 4) == summary["final_gap"]
        and round(max(gaps), 4) == summary["max_gap"]
    )


def qa_code(rerun=False):
    r = Report("qa-code")
    for f in list((ROOT / "python").glob("*.py")) + list((ROOT / "scripts").glob("*.py")):
        res = run([sys.executable, "-m", "py_compile", str(f)])
        (r.ok if res.returncode == 0 else r.fail)("compiles", f.name)
    cfg = json.loads((ROOT / "python" / "experiment_config.json").read_text(encoding="utf-8"))
    (r.ok if isinstance(cfg.get("random_seed"), int) else r.fail)("fixed random seed", str(cfg.get("random_seed")))
    src = (ROOT / "python" / "generate_chart.py").read_text(encoding="utf-8")
    (r.ok if "StandardScaler().fit(X_tr)" in src else r.fail)("scaler fitted on training split only (no leakage)")
    (r.ok if re.search(r"partial_fit\(X_tr_s", src) and "partial_fit(X_te" not in src else r.fail)(
        "model never fitted on the test split")
    s = json.loads((ROOT / "python" / "data" / "digits_summary.json").read_text(encoding="utf-8"))
    csvp = ROOT / "python" / "data" / "digits_accuracy.csv"
    with csvp.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    try:
        same = experiment_data_agrees(rows, s, cfg["epochs"])
    except (KeyError, TypeError, ValueError):
        same = False
    (r.ok if same else r.fail)("CSV epoch order, final/best scores, loss and gaps agree with summary", f"{len(rows)} epochs")
    fig = ROOT / "assets" / "charts" / "fig5_1_accuracy.pdf"
    (r.ok if fig.exists() and fig.stat().st_mtime >= csvp.stat().st_mtime else r.fail)("figure 5.1 newer than its CSV")
    if rerun:
        tmp = Path(tempfile.mkdtemp())
        try:
            shutil.copytree(ROOT / "python", tmp / "python", ignore=shutil.ignore_patterns("data", "__pycache__"))
            (tmp / "assets" / "charts").mkdir(parents=True)
            res = run([sys.executable, "-c", "import sys; sys.path.insert(0,'python'); import generate_chart as g; g.run()"], cwd=tmp)
            output = tmp / "python" / "data" / "digits_accuracy.csv"
            if res.returncode or not output.is_file():
                r.fail("experiment re-run produced CSV", f"exit {res.returncode}: {res.stderr[-200:]}")
            else:
                same = output.read_bytes() == csvp.read_bytes()
                (r.ok if same else r.fail)("experiment reproducible (re-run, byte-identical CSV)")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return r


# ------------------------------------------------------------------ qa-img
def qa_img():
    r = Report("qa-img")
    conv = (ROOT / "scripts" / "txt2tex.py").read_text(encoding="utf-8")
    figmap = dict(re.findall(r'"([\dנ]+\.\d+)": \("(?:tikz|pdf)", "([^"]+)"\)', conv))
    for p in txt_units():
        t = body(p)
        ids = re.findall(r"^\[איור\s+([\dנ]+)\.(\d+):", t, re.M)
        nums = [int(b) for a, b in ids]
        if nums != list(range(1, len(nums) + 1)):
            r.fail("figure numbers in order of appearance", f"{p.name}: {ids}")
        for a, b in ids:
            path = figmap.get(f"{a}.{b}")
            (r.ok if path and (ROOT / path).exists() else r.fail)("figure asset exists", f"{a}.{b} -> {path}")
    # IR-14: Matplotlib 3.11 lays out Hebrew right-to-left itself; he() must not reverse it again.
    try:
        import importlib.util, matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt, numpy as np
        fig = plt.figure(figsize=(3, 1), dpi=100)
        fig.text(0.02, 0.3, "ש" + "." * 25, family="Assistant", fontsize=20)
        fig.canvas.draw()
        ink = np.asarray(fig.canvas.buffer_rgba())[:, :, 0] < 128
        plt.close(fig)
        rows = np.where(ink.any(axis=1))[0]
        cols = np.where(ink[: rows.min() + 8].any(axis=0))[0]     # the letter is taller than the dots
        rtl = cols.size and cols.mean() > ink.shape[1] / 2         # RTL: the letter ends up after the dots
        spec = importlib.util.spec_from_file_location("mf", ROOT / "python" / "make_figures.py")
        mf = importlib.util.module_from_spec(spec); spec.loader.exec_module(mf)
        consistent = (mf.he("אב") == "אב") == bool(rtl)
        (r.ok if consistent else r.fail)("chart Hebrew in correct order (IR-14)",
                                         f"matplotlib bidi={'yes' if rtl else 'no'}, he() reverses={'no' if mf.he('אב') == 'אב' else 'yes'}")
    except Exception as e:  # noqa: BLE001
        r.warn("chart Hebrew in correct order (IR-14)", f"check could not run: {e}")
    ext = [f.name for f in (ROOT / "assets" / "images").glob("*") if f.name != ".gitkeep"]
    (r.ok if not ext else r.warn)("no external images", ", ".join(ext) or "assets/images is empty")
    for f in (ROOT / "assets" / "charts").glob("*.pdf"):
        out = run(["pdffonts", str(f)]).stdout
        (r.fail if "Type 3" in out else r.ok)("chart fonts are not Type 3", f.name)
    if PDF.exists():
        out = run(["pdffonts", str(PDF)]).stdout
        notemb = [l for l in out.splitlines()[2:] if l.split() and " no " in l[50:62]]
        (r.ok if not notemb else r.fail)("all PDF fonts embedded", f"{len(notemb)} not embedded")
    return r


# ------------------------------------------------------------------ qa-typeset
def qa_typeset():
    r = Report("qa-typeset")
    if not LOG.exists() or not PDF.exists():
        r.fail("compiled output exists", "main.log / main.pdf missing"); return r
    log = LOG.read_text(encoding="utf-8", errors="replace")
    errs = re.findall(r"^! .*|^\S+:\d+: .*", log, re.M)
    (r.ok if not errs else r.fail)("no LaTeX errors", "; ".join(errs[:3]))
    undef = re.findall(r"(?:Citation|Reference) `([^']+)' .*undefined", log)
    (r.ok if not undef else r.fail)("no undefined references or citations", ", ".join(sorted(set(undef))[:8]))
    (r.ok if "Label(s) may have changed" not in log else r.warn)("labels stable (no rerun needed)")
    miss = sorted(set(re.findall(r"Missing character: There is no (\S+)", log)))
    (r.ok if not miss else r.fail)("no missing glyphs", " ".join(miss))
    over = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide", log)]
    big = [x for x in over if x > 5]
    (r.ok if not big else r.fail)("no text beyond the margins (overfull > 5pt)", f"{len(over)} overfull, {len(big)} > 5pt, max {max(over, default=0):.1f}pt")
    info = run(["pdfinfo", str(PDF)]).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    auth = re.search(r"Author:\s*(.*)", info)
    (r.ok if auth and auth.group(1).strip() else r.fail)("PDF author metadata set", auth.group(1).strip() if auth else "")
    # M5B: every printed page number equals the PDF page index; no raw TeX markup in the text.
    full = run(["pdftotext", "-enc", "UTF-8", "-layout", str(PDF), "-"]).stdout.split("\f")
    bad = []
    for i, pg in enumerate(full[:pages], 1):
        lines = [l.strip() for l in pg.splitlines() if l.strip()]
        num = lines[-1] if lines and lines[-1].isdigit() else None
        if num is not None and int(num) != i:
            bad.append(f"{i}->{num}")
    (r.ok if not bad else r.fail)("printed page numbers equal PDF page numbers", ", ".join(bad[:6]) or f"{pages} pages")
    rawtex = []
    for i, pg in enumerate(full[:pages], 1):
        for l in pg.splitlines():
            if "http" in l or "doi" in l.lower():
                continue
            if re.search(r"\\[A-Za-z]+|_\{|\^\{|\b[A-Za-z]_[A-Za-z0-9]\b|\d\^\d|textbackslash|textasciicircum", l):
                rawtex.append(f"p{i}: {l.strip()[:50]}")
    (r.ok if not rawtex else r.fail)("no raw TeX markup in the PDF text", "; ".join(rawtex[:4]))
    # M8 regressions (v1.0.1): a URL never breaks right after its scheme; citations are tied to
    # the preceding word, so a bare "[36]." cannot open a line or a page.
    plain = run(["pdftotext", "-enc", "UTF-8", str(PDF), "-"]).stdout
    # pdftotext joins a broken URL with a space ("https: //osha...", v1.0 entry [60])
    cut = [m[0] for m in re.finditer(r"https?:/{0,2}\s+/*\S{0,20}", plain)]
    (r.ok if not cut else r.fail)("no URL broken right after its scheme (D-m5b-06)", "; ".join(cut[:3]))
    loose = [f"{f.name}:{n}" for f in sorted((ROOT / "latex" / "chapters").glob("*.tex"))
             for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1)
             if " \\cite{" in l and not l.startswith("\\figurenote")]
    (r.ok if not loose else r.fail)("in-text citations tied to the previous word (no widow \"[36].\")", ", ".join(loose[:5]))
    # M8 review r1: Hebrew inside a monospace path prints reversed (F-01); TXT paragraphs must stay
    # paragraphs: two consecutive prose lines in generated TeX are merged by LaTeX (F-10, IR-29)
    gen = sorted((ROOT / "latex" / "chapters").glob("*.tex"))
    heb_url = [f"{f.name}: {m[0][:30]}" for f in gen
               for m in re.finditer(r"\\nolinkurl\{[^}]*[\u0590-\u05FF][^}]*\}", f.read_text(encoding="utf-8"))]
    (r.ok if not heb_url else r.fail)("no Hebrew inside \\nolinkurl paths (F-01)", "; ".join(heb_url[:3]))
    merged = []
    for f in gen:
        ls = f.read_text(encoding="utf-8").splitlines()
        merged += [f"{f.name}:{n}" for n in range(1, len(ls))
                   if all(re.match(r"[\u0590-\u05FF$\"(]", x) and " & " not in x   # table rows are not prose
                          for x in (ls[n - 1], ls[n]))]
    (r.ok if not merged else r.fail)("TXT paragraph breaks kept in generated TeX (F-10)", ", ".join(merged[:5]))
    # M8, F-15: near-empty chapter-end pages (layout.py fixes them by tightening; any that remain at
    # the maximum level are reported, not hidden). WARN, because the remedy is a design decision.
    toc = (ROOT / "main.toc").read_text(encoding="utf-8", errors="replace") if (ROOT / "main.toc").exists() else ""
    starts = [int(p) for p in re.findall(r"\\contentsline \{chapter\}\{[^\n]*?\}\{(\d+)\}\{", toc)]
    sparse = []
    for a, b in zip(starts, starts[1:]):
        last = b - 1
        if last > a and len([l for l in full[last - 1].splitlines() if l.strip()]) < 14:
            sparse.append(str(last))
    (r.ok if not sparse else r.warn)("no near-empty chapter-end page (< 14 lines)", "pages " + ", ".join(sparse) if sparse else "")
    (r.ok if pages >= MIN_PAGES else r.fail)(f"at least {MIN_PAGES} pages", f"{pages} pages")
    ph = [p.name for p in txt_units() if re.search(r"\[ממתין", body(p))]
    (r.ok if not ph else r.fail)("no placeholders in TXT sources", ", ".join(ph))
    gen = [f.name for f in (ROOT / "latex").rglob("*.tex") if "\\placeholder{" in f.read_text(encoding="utf-8")]
    (r.ok if not gen else r.fail)("no placeholders in generated TeX", ", ".join(gen))
    toc = (ROOT / "main.toc")
    if toc.exists():
        n = len(re.findall(r"\\contentsline \{chapter\}", toc.read_text(encoding="utf-8", errors="replace")))
        (r.ok if n >= 10 else r.fail)("TOC lists abstract, 7 chapters, appendix and references", f"{n} chapter entries")
    for kind, ext in (("figures", "lof"), ("tables", "lot")):
        f = ROOT / f"main.{ext}"
        n = len(re.findall(r"\\contentsline", f.read_text(encoding="utf-8", errors="replace"))) if f.exists() else 0
        (r.ok if n else r.fail)(f"list of {kind} populated", f"{n} entries")
    return r


# ------------------------------------------------------------------ qa-infra
REQUIRED = ["main.tex", "latex/aibook.cls", "references.bib", ".latexmkrc", "scripts/build.py",
            "scripts/txt2tex.py", "scripts/make_bib.py", "scripts/qa.py", "python/generate_chart.py",
            "python/make_figures.py", "python/experiment_config.json", "docs/PRD.md", "docs/PLAN.md",
            "docs/TODO.md", "docs/STATUS.md", "docs/INCIDENTS.md", "requirements.txt"]


def qa_infra():
    r = Report("qa-infra")
    for f in REQUIRED:
        (r.ok if (ROOT / f).exists() else r.fail)("required file", f)
    for p in txt_units():
        if p.stem == "abstract":
            continue
        tex = ROOT / "latex" / "chapters" / f"{p.stem}.tex"
        (r.ok if tex.exists() and tex.stat().st_mtime >= p.stat().st_mtime else r.fail)(
            "generated TeX up to date with its TXT", tex.name)
    bib = (ROOT / "references.bib").read_text(encoding="utf-8")
    keys = set(re.findall(r"@\w+\{(S-ch\d\d-\d\d),", bib))
    cited = set()
    for p in txt_units():
        cited |= set(re.findall(r"S-ch\d\d-\d\d", body(p)))
    missing = sorted(cited - keys)
    (r.ok if not missing else r.fail)("every cited source has a bib entry", ", ".join(missing))
    main = (ROOT / "main.tex").read_text(encoding="utf-8")
    for need in ("\\tableofcontents", "\\listoffigures", "\\listoftables", "\\printbibliography", "\\makecover"):
        (r.ok if need in main else r.fail)("main.tex element", need)
    (r.ok if "pdf_mode = 4" in (ROOT / ".latexmkrc").read_text() else r.fail)("latexmk uses LuaLaTeX")
    return r


# ------------------------------------------------------------------ qa-cls-version
def qa_cls_version():
    r = Report("qa-cls-version")
    cls = (ROOT / "latex" / "aibook.cls").read_text(encoding="utf-8")
    pv = re.search(r"\\ProvidesClass\{aibook\}\[(\d{4})/(\d\d)/(\d\d) v([\d.]+)", cls)
    iv = re.search(r"\\def\\aibook@version\{([\d.]+)\}", cls)
    cl = re.findall(r"^%\s+(\d+\.\d+\.\d+) \((\d{4}-\d\d-\d\d)\)", cls, re.M)
    if not (pv and iv and cl):
        r.fail("version fields present"); return r
    (r.ok if pv[4] == iv[1] == cl[-1][0] else r.fail)("ProvidesClass = \\aibook@version = latest CHANGELOG", f"{pv[4]} / {iv[1]} / {cl[-1][0]}")
    (r.ok if f"{pv[1]}-{pv[2]}-{pv[3]}" == cl[-1][1] else r.fail)("ProvidesClass date = latest CHANGELOG date")
    if LOG.exists():
        log = LOG.read_text(encoding="utf-8", errors="replace")
        (r.ok if f"v{pv[4]}" in log else r.fail)("compiled with this class version", f"v{pv[4]} in main.log")
    return r


SKILLS = {"bidi": qa_bidi, "table": qa_table, "code": qa_code, "img": qa_img,
          "typeset": qa_typeset, "infra": qa_infra, "cls-version": qa_cls_version}


def write_report(items):
    out = ROOT / "agents" / "runs" / "qa"
    out.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    counts = {s: sum(1 for i in items if i["status"] == s) for s in ("PASS", "WARN", "FAIL")}
    lines = [f"# דוח qa-super ({stamp})", "", "> נוצר על ידי `python scripts/qa.py super`. כל שורה היא בדיקה דטרמיניסטית.", "",
             f"**PASS {counts['PASS']} · WARN {counts['WARN']} · FAIL {counts['FAIL']}**", "",
             "| Skill | מצב | בדיקה | פירוט |", "|---|---|---|---|"]
    for i in items:
        lines.append(f"| {i['skill']} | {i['status']} | {i['check']} | {i['detail'].replace('|', '/')} |")
    (out / "qa_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "qa_report.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    return counts


def main():
    args = sys.argv[1:] or ["super"]
    which, rerun = args[0], "--rerun" in args
    names = list(SKILLS) if which == "super" else [which]
    items = []
    for n in names:
        rep = SKILLS[n](rerun) if n == "code" else SKILLS[n]()
        items += rep.items
    counts = write_report(items) if which == "super" else None
    for i in items:
        if i["status"] != "PASS":
            print(f"{i['status']:4} {i['skill']:15} {i['check']} :: {i['detail']}")
    tot = {s: sum(1 for i in items if i["status"] == s) for s in ("PASS", "WARN", "FAIL")}
    print(f"qa {which}: PASS {tot['PASS']} WARN {tot['WARN']} FAIL {tot['FAIL']}")
    return 1 if tot["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
