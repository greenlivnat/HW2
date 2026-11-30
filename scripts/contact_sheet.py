"""Render every page of a PDF into contact sheets for a quick full-book visual review.

  python scripts/contact_sheet.py [book.pdf] [--out build_logs/contact] [--dpi 45] [--cols 4] [--rows 3]

Each sheet holds cols*rows pages labelled with their physical page number. Output PNGs go to
--out (git-ignored by default). Uses poppler's pdftoppm and Pillow (installed with Matplotlib).
"""
import argparse, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", nargs="?", default=str(ROOT / "book.pdf"))
    ap.add_argument("--out", default=str(ROOT / "build_logs" / "contact"))
    ap.add_argument("--dpi", type=int, default=45)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--rows", type=int, default=3)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", str(a.dpi), "-png", a.pdf, f"{tmp}/p"], check=True)
        pages = sorted(Path(tmp).glob("p-*.png"), key=lambda p: int(p.stem.split("-")[1]))
        if not pages:
            raise SystemExit("no pages rendered")
        w, h = Image.open(pages[0]).size
        per = a.cols * a.rows
        for s in range(0, len(pages), per):
            sheet = Image.new("RGB", (a.cols * (w + 10) + 10, a.rows * (h + 30) + 10), "#888888")
            d = ImageDraw.Draw(sheet)
            for i, p in enumerate(pages[s:s + per]):
                # right-to-left placement, like the book
                c, r = a.cols - 1 - i % a.cols, i // a.cols
                x, y = 10 + c * (w + 10), 10 + r * (h + 30)
                sheet.paste(Image.open(p).convert("RGB"), (x, y + 20))
                d.text((x + 4, y + 4), f"p.{s + i + 1}", fill="white")
            name = out / f"sheet_{s // per + 1:02d}.png"
            sheet.save(name)
            print(name)


if __name__ == "__main__":
    main()
