"""Write specimen/catalogue.typ: every glyph of the four Kis 1691 fonts, with the number of printed
impressions each clean glyph was averaged from, and what each font lacks.

Usage: python -I -X utf8 scripts/kis_catalogue.py
then:  typst compile --ignore-system-fonts --font-path <release>/fonts specimen/catalogue.typ catalogue.pdf
(the .typ names the published family, so compile it against the renamed release fonts).

Reads fonts/*.otf (cmap and GSUB ligatures) and each face's final averages (glyphs.json, impression
counts). Nothing is set in a fallback font: a character the font lacks is listed, not drawn.
"""
import os, json, unicodedata
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = ("Magalotti, Saggi di naturali esperienze (Florence: Cecchi, 1691), Bayerische Staatsbibliothek copy, "
       "MDZ bsb10944270")
FACES = [  # (heading, file, family, typst style, config, pages)
    ("Text roman", "KisSaggi-Roman.otf", "Kis 1691", "normal", "saggi_roman",
     "canvases 18, 48, 55, 86, 155, 195, 236, 242, 246"),
    ("Text italic", "KisSaggi-Italic.otf", "Kis 1691", "italic", "saggi_italic",
     "canvases 300-303, 310, 311 (the index)"),
]

# what an Italian text of the 1690s could call for; anything here a font lacks is listed
EXPECTED = (list("ABCDEFGHILMNOPQRSTUVZabcdefghilmnopqrstuvzàèìòù0123456789")
            + list(".,;:?!()&-’") + ["ſ"])
FEATS = '("liga", "hlig", "ccmp")'
PRES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬅ": "ſt"}  # presentation forms


def esc(s):
    return "".join("\\" + c if c in '\\#*_[]$@<>`"~=/+-' else c for c in s)


STANDIN = {"J": "I", "U": "V", "W": "VV", "w": "vv", "'": "’"}  # typed letter -> what it prints, where the fount has no sort of its own


def standins(path):
    t = TTFont(path); c = t.getBestCmap(); out = []
    for a, b in STANDIN.items():
        if ord(a) in c and (c[ord(a)] == c.get(ord(b[0])) if len(b) == 1 else True):
            out.append((a, b))
    return out


def inventory(path):
    skip = {ord(a) for a, _ in standins(path)}
    t = TTFont(path)
    cmap = t.getBestCmap()
    rev = {g: chr(u) for u, g in cmap.items()}
    items = {}
    for u, g in sorted(cmap.items()):
        if u in skip or u in (0x20, 0x0303) or g == ".notdef":
            continue
        items[g] = chr(u)
    if "GSUB" in t:
        for L in t["GSUB"].table.LookupList.Lookup:
            for st in L.SubTable:
                st = getattr(st, "ExtSubTable", st)
                for first, ligs in getattr(st, "ligatures", {}).items():
                    for l in ligs:
                        s = rev.get(first, "") + "".join(rev.get(c, "") for c in l.Component)
                        items.setdefault(l.LigGlyph, unicodedata.normalize("NFC", s))
    return items


def counts(avg):
    g = json.load(open(os.path.join(ROOT, avg, "glyphs.json"), encoding="utf-8"))["glyphs"]
    return {unicodedata.normalize("NFC", v["ch"]): v["n"] for v in g.values()}


def sort_key(s):
    c = s[0]
    grp = 0 if c.isupper() else 1 if c.islower() or c == "ſ" else 2 if c.isdigit() else 3
    return (grp, unicodedata.normalize("NFD", s)[0].lower(), len(s), s)


def main():
    out = ['#set page(paper: "a4", margin: (x: 16mm, y: 15mm), footer: context align(center, text(size: 8pt, fill: luma(110), counter(page).display())))',
           '#set text(font: "Libertinus Serif", size: 9pt)',
           '#let lab(t) = text(size: 6.5pt, fill: luma(90), t)',
           '#align(center)[#text(size: 20pt)[Kis 1691] #linebreak() #text(size: 10pt)[Catalogue of the four fonts: every glyph, and what each lacks]]',
           '#v(4mm)',
           '#text(size: 8.5pt)[Each cell shows a glyph at 24 pt. Under the clean fonts, the number is how many printed impressions the glyph was averaged from (1 or 2: a single eye-checked impression). Ligatures are reached by typing their letters. Nothing is set in a fallback font.]',
           '#v(3mm)']
    summary = []
    for head, fn, fam, style, cfg, pages in FACES:
        r = json.load(open(os.path.join(ROOT, "work", cfg + "_result.json"), encoding="utf-8"))
        body = round(r["pitch_in"] * 72, 1)
        for imp in (False, True):
            f = fn.replace("KisSaggi", "KisSaggiImpression") if imp else fn
            items = inventory(os.path.join(ROOT, "fonts", f))
            n = {} if imp else counts(r["templates"])
            fam2 = fam + (" Impression" if imp else "")
            h = head + (", Impression" if imp else "")
            src = ("As above, but each glyph is the single most typical real impression." if imp
                   else f"{SRC}, {pages}.")
            chars = set(items.values())
            st = standins(os.path.join(ROOT, "fonts", f))
            missing = [c for c in EXPECTED if c not in chars and c not in dict(st)]
            summary.append((h, len(items), missing))
            out.append(f'#block(breakable: false)[#heading(level: 2)[{esc(h)}: {len(items)} glyphs] #text(size: 8pt)[{esc(src)} Body {body} pt.]]')
            cells = []
            for s in sorted(set(items.values()), key=sort_key):
                c = PRES.get(s, s)
                k = f" · {n[c]}" if c in n else ""
                name = "U+" + "+".join(f"{ord(ch):04X}" for ch in s) if len(s) == 1 else esc(s)
                lit = s.replace(chr(92), chr(92) * 2).replace(chr(34), chr(92) + chr(34))
                cells.append(f'box(width: 100%)[#align(center)[#text(font: "{fam2}", style: "{style}", size: 24pt, features: {FEATS}, top-edge: "ascender", bottom-edge: "descender", "{lit}") #linebreak() #lab[{name}{k}]]]')
            out.append("#grid(columns: 10, row-gutter: 2.5mm, column-gutter: 1mm,\n  " + ",\n  ".join(cells) + ")")
            ms = ", ".join(esc(c) for c in missing)
            out.append(f'#v(2mm) #text(size: 8.5pt)[*Not in this font:* {ms or "nothing"}. (Absent from the blocks harvested so far.)]')
            out.append(f'#v(1mm) #text(size: 8.5pt)[*Stand-ins, not sorts of the fount:* {", ".join(esc(a) + " prints " + esc(b) for a, b in st)}.]')
            out.append("#v(6mm)")
    os.makedirs(os.path.join(ROOT, "specimen"), exist_ok=True)
    open(os.path.join(ROOT, "specimen", "catalogue.typ"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    for h, k, m in summary:
        print(f"{h}: {k} glyphs; missing {' '.join(m)}")


if __name__ == "__main__":
    main()
