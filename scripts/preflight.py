"""Environment preflight: run before the first build on a new machine.

  python scripts/preflight.py

Checks every tool the build needs and runs two real smoke tests, because a version probe alone
can pass while the build fails (this is what happened in Liat's independent review, see
docs/INCIDENTS.md IR-20):
  1. a one-page LuaLaTeX + fontspec + polyglossia document with the Assistant font, compiled
     in a temporary directory (catches a TeX distribution that cannot create lualatex.fmt or
     write its user configuration, and a missing Assistant font);
  2. Matplotlib resolving the Assistant font without falling back to DejaVu Sans.
Exit code 0 = ready to build, 1 = at least one blocking problem (each line says how to fix it).
"""
import importlib, shutil, subprocess, sys, tempfile, warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
problems = []


def check(ok, name, detail="", fix=""):
    print(f"[{'ok' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
    if not ok:
        problems.append(name)
        if fix:
            print(f"       fix: {fix}")


def run(cmd, **kw):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=kw.pop("timeout", 180), **kw)
    except (OSError, subprocess.TimeoutExpired) as e:
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def main():
    v = sys.version_info
    check(v >= (3, 11), "Python >= 3.11", sys.version.split()[0],
          "install Python 3.11+ (the project was built with 3.13.2); on Windows call `python`, not `py`")
    for mod in ("matplotlib", "sklearn", "numpy"):
        try:
            m = importlib.import_module(mod)
            check(True, f"Python package {mod}", getattr(m, "__version__", ""))
        except ImportError:
            check(False, f"Python package {mod}", "not importable",
                  "python -m pip install -r requirements.txt")
    for tool, fix in (("lualatex", "install MiKTeX or TeX Live (LuaLaTeX engine)"),
                      ("biber", "MiKTeX console: install package 'biber'"),
                      ("latexmk", "MiKTeX: install 'latexmk'; it also needs Perl (Strawberry Perl on Windows)"),
                      ("pdfinfo", "install poppler (MiKTeX ships pdfinfo/pdftotext/pdftoppm)"),
                      ("pdftotext", "install poppler"), ("pdftoppm", "install poppler"),
                      ("pdffonts", "install poppler")):
        path = shutil.which(tool)
        first = run([tool, "--version" if tool not in ("pdfinfo", "pdftotext", "pdftoppm", "pdffonts") else "-v"])
        ver = (first.stdout or first.stderr).strip().splitlines()[0] if path and (first.stdout or first.stderr) else ""
        check(bool(path), tool, ver or "not on PATH", fix)

    # Smoke test 1: the real engine with the real font and the Hebrew stack
    if shutil.which("lualatex"):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "t.tex").write_text(
                "\\documentclass{article}\\usepackage{fontspec}\\usepackage{polyglossia}"
                "\\setmainlanguage{hebrew}\\setotherlanguage{english}\\setmainfont{Assistant}"
                "\\newfontfamily\\hebrewfont[Script=Hebrew]{Assistant}"
                "\\begin{document}שלום \\textenglish{Hello}\\end{document}\n", encoding="utf-8")
            res = run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", "t.tex"], cwd=tmp, timeout=300)
            pdf = Path(tmp) / "t.pdf"
            log = (Path(tmp) / "t.log").read_text(encoding="utf-8", errors="replace") if (Path(tmp) / "t.log").exists() else ""
            if res.returncode == 0 and pdf.exists():
                check(True, "LuaLaTeX smoke compile (fontspec + polyglossia + Assistant)", "PDF produced")
            else:
                text = res.stdout + res.stderr + log
                if "not found" in text and "Assistant" in text:
                    fix = "install the Assistant font (OFL, Google Fonts) for all users, then run `luaotfload-tool --update`"
                elif "fmt" in text or "format" in text.lower() or "Permission" in text or "error 5" in text:
                    fix = ("the TeX distribution cannot write its format/config files: run once outside any "
                           "sandbox as the same user (`lualatex --version`, `initexmf --dump=lualatex` on MiKTeX), "
                           "or give the user profile write access")
                else:
                    fix = "read the log lines above; run `lualatex t.tex` by hand in an empty folder"
                tail = [l for l in text.splitlines() if l.strip()][-3:]
                check(False, "LuaLaTeX smoke compile", " | ".join(tail)[:300], fix)

    # Smoke test 2: Matplotlib must find Assistant (charts embed it as TrueType, pdf.fonttype=42)
    try:
        from matplotlib import font_manager
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            try:
                path = font_manager.findfont("Assistant", fallback_to_default=False)
                check("Assistant" in Path(path).name, "Matplotlib finds the Assistant font", Path(path).name)
            except Exception as e:
                check(False, "Matplotlib finds the Assistant font", str(e)[:120],
                      "install Assistant, then delete the Matplotlib font cache "
                      "(python -c \"import matplotlib; print(matplotlib.get_cachedir())\") and re-run")
    except ImportError:
        pass

    print()
    if problems:
        print(f"NOT READY: {len(problems)} blocking problem(s): " + ", ".join(problems))
        sys.exit(1)
    print("READY: python scripts/build.py")


if __name__ == "__main__":
    main()
