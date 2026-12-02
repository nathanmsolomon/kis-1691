"""Write specimen/specimen.typ: the Kis 1691 roman and italic set with the words of their own Saggi
blocks, keeping only words whose every letter the font has (so nothing falls back or is invented).

Usage: python -I -X utf8 scripts/kis_specimen.py
then:  typst compile --ignore-system-fonts --font-path <release>/fonts specimen/specimen.typ specimen.pdf
"""
import json, os, re
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACES = [  # (heading, file, typst style, config)
    ("Text roman", "KisSaggi-Roman.otf", "normal", "saggi_roman"),
    ("Text italic", "KisSaggi-Italic.otf", "italic", "saggi_italic"),
]


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def words(cfg, font):
    have = set(chr(u) for u in TTFont(font).getBestCmap())
    c = json.load(open(os.path.join(ROOT, "configs", cfg + ".json"), encoding="utf-8"))
    trans = [c["trans"]] if isinstance(c["trans"], str) else [c["trans"][k] for k in sorted(c["trans"], key=int)]
    out = []
    for tr in trans:
        toks = []
        for line in open(os.path.join(ROOT, tr), encoding="utf-8"):
            ws = line.split()
            if toks and toks[-1].endswith("-") and ws and len(toks[-1]) > 1:
                ws[0] = toks.pop()[:-1] + ws[0]
            toks += ws
        for w in toks:
            if "LIG:" in w:
                continue
            plain = re.sub(r"\{([^}]*)\}", r"\1", w)
            if all(ch in have for ch in plain):
                out.append(plain)
    # the book sets a space before , ; : . as printed; close it up for reading
    return re.sub(r" ([,;:.?])", r"\1", " ".join(out))


def cut(text, n):
    if len(text) <= n:
        return text
    return text[:n].rsplit(" ", 1)[0]


def main():
    L = ['#set page(paper: "a4", margin: (x: 18mm, y: 16mm), footer: context align(center, text(font: "Libertinus Serif", size: 8pt, fill: luma(110), counter(page).display())))',
         '#set par(justify: false, spacing: 0pt)',
         '#let lab(t) = text(font: "Libertinus Serif", style: "normal", size: 8pt, fill: rgb("#8a2b1d"), t)',
         '#align(center)[#text(font: "Kis 1691", size: 36pt)[Kis #text(style: "italic")[1691]] #v(2mm) #text(font: "Libertinus Serif", size: 10pt)[The Florentine founts attributed to Nicholas Kis, as printed in Magalotti\'s #emph[Saggi di naturali esperienze] (Florence, 1691)]]',
         '#v(3mm)',
         '#text(font: "Libertinus Serif", size: 8.5pt)[Each face is set with words from its own harvested blocks, in the order printed, leaving out any word with a letter the font lacks. (The roman has no figures; the title’s figures are the roman oldstyle figures that the book sets in italic text, from the italic font.) Each is shown at its measured body (the size it printed at), then at a text size; the Impression version follows. Nothing is set in a fallback font.]',
         '#v(6mm)']
    for head, fn, st, cfg in FACES:
        r = json.load(open(os.path.join(ROOT, "work", cfg + "_result.json"), encoding="utf-8"))
        body = round(r["pitch_in"] * 72, 1)
        text = words(cfg, os.path.join(ROOT, "fonts", fn))
        L.append(f'#block(breakable: false)[#lab[{head} · body {body} pt · Kis 1691{" Italic" if st == "italic" else ""}]')

        def blk(f, size, lead, n):
            return (f'#block[#set text(font: "{f}", style: "{st}", size: {size}pt, features: ("hlig",))\n'
                    f'#set par(leading: {lead}pt)\n#{q(cut(text, n))}]')
        L.append('#v(1.5mm) ' + blk("Kis 1691", body, round(body * 0.25, 2), 260))
        L.append('#v(3mm) ' + blk("Kis 1691", 13, 4.5, 700))
        L.append('#v(2mm) #lab[Impression] #v(1mm) ' + blk("Kis 1691 Impression", 13, 4.5, 350) + ']')
        L.append('#v(8mm)')
    os.makedirs(os.path.join(ROOT, "specimen"), exist_ok=True)
    open(os.path.join(ROOT, "specimen", "specimen.typ"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    print("specimen/specimen.typ written")


if __name__ == "__main__":
    main()
