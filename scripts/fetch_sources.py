"""Download the pages of the Saggi (1691) that the fonts are built from, and cut the blocks.

Usage: python -I -X utf8 scripts/fetch_sources.py [--all]

Source: Magalotti, Saggi di naturali esperienze fatte nell'Accademia del Cimento (Florence:
Giovanni Filippo Cecchi, 1691), Bayerische Staatsbibliothek copy, Muenchener
DigitalisierungsZentrum bsb10944270 (rights statement NoC-NC 1.0: no copyright, non-commercial
use of the scans). The pages are fetched full size from the MDZ IIIF image server into
sources/raw/bsb10944270/page<canvas>.jpg (canvas numbers are 1-based, as in configs/blocks.json);
then every block in configs/blocks.json is cut, rotated, scaled to 600 ppi and (italics) sheared
upright into work/blocks/ by prep_block.py.

Only the 15 pages the blocks use are downloaded (about 20 MB); --all fetches all 320 canvases.
Existing files are kept, so a re-run fills pages that failed (MDZ sometimes answers 502).
"""
import json, os, re, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "bsb10944270"
MANIFEST = f"https://api.digitale-sammlungen.de/iiif/presentation/v2/{ID}/manifest"
UA = {"User-Agent": "kis-1691-fetch"}
OUT = os.path.join(ROOT, "sources", "raw", ID)


def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 10000:
        return False
    for k in range(6):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
            if len(data) < 10000:
                raise IOError("short response")
            open(dest + ".part", "wb").write(data)
            os.replace(dest + ".part", dest)
            return True
        except Exception as e:
            print("retry", url, e)
            time.sleep(10 * (k + 1))
    print("FAILED", url)
    return False


def main():
    os.makedirs(OUT, exist_ok=True)
    blocks = json.load(open(os.path.join(ROOT, "configs", "blocks.json"), encoding="utf-8"))
    m = json.load(urllib.request.urlopen(urllib.request.Request(MANIFEST, headers=UA), timeout=120))
    json.dump(m, open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8"), indent=0)
    canvases = m["sequences"][0]["canvases"]
    if "--all" in sys.argv:
        want = range(1, len(canvases) + 1)
    else:
        want = sorted({int(re.search(r"page(\d+)\.jpg", b["src"]).group(1)) for b in blocks.values()})
    for i in want:
        sid = canvases[i - 1]["images"][0]["resource"]["service"]["@id"]
        if get(sid + "/full/full/0/default.jpg", os.path.join(OUT, f"page{i:04d}.jpg")):
            print("page", i)
    os.makedirs(os.path.join(ROOT, "work", "blocks"), exist_ok=True)
    for name in blocks:
        subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(ROOT, "scripts", "prep_block.py"),
                        os.path.join("configs", "blocks.json"), name], cwd=ROOT, check=True)
    print("done:", len(want), "pages,", len(blocks), "blocks in work/blocks/")


if __name__ == "__main__":
    main()
