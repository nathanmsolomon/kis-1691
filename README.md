# Kis 1691

Digital reconstructions of the text roman and italic of Lorenzo Magalotti's *Saggi di
naturali esperienze fatte nell'Accademia del Cimento* (Florence: Giovanni Filippo Cecchi,
1691), a folio set in founts attributed to **Nicholas Kis** (Miklós Tótfalusi Kis,
1650–1702), the Hungarian punchcutter who worked in Amsterdam in the 1680s. The fonts are
built from impressions of the real type in the Bayerische Staatsbibliothek copy of the book,
not redrawn.

![Specimen](specimen/specimen1.png)

## The fonts

| Family | Style | Fount | Body (line pitch) | Glyphs | Fidelity: font vs print (print vs print) |
|---|---|---|---|---|---|
| Kis 1691 | Regular | Saggi text roman | ~23.8 pt | 60 | **0.886** (0.848) |
| | Italic | Saggi text italic | ~23.7 pt | 54 | **0.878** (0.829) |

Each style comes in two versions:

- **Kis 1691**: the shape of the type itself, estimated by registering and averaging every
  impression of each letter in the harvested pages.
- **Kis 1691 Impression**: one real, typical impression of each sort, as it printed, with
  its ink spread and wear.

Fidelity is the median overlap (IoU) between each letter of the font and its printed
impressions; in both fonts it beats the overlap of the impressions with each other.

## Partial fonts, on purpose

The fonts are built from fifteen 12-line blocks of one book: nine pages of the main text
(roman) and six pages of the index (italic). Nothing is invented: a letter is in a font
only when real impressions of it exist in those blocks. The only stand-ins are the printers' own: two v's or V's set
close for w and W, I for J in the roman, V for U in the italic. The catalogue
([specimen/Kis1691_catalogue.pdf](specimen/Kis1691_catalogue.pdf)) shows every glyph, the
number of impressions it was averaged from, and what each font lacks.

- **Roman:** lower case without j, k, w, x, y (rare or absent in Italian); capitals A–V
  without J (J and W do not occur in the harvested text; they print as I and VV); à è ì ò ù; long s with ſi, ſſ,
  ſſi, ſt, fi; , . ; : ? - ’. **No figures.**
- **Italic:** the same lower case; à è ò ù; capitals A, C, F, G, M, T, V only (U prints as V, W as VV; there is no I, so no J); &; ſi, ſſi,
  ſt, ff, fi; , . ; - ’. Its figures are the **roman** oldstyle figures, which the book sets in
  italic text (the fount has no italic figures of its own), so they are upright in an
  italic font.
- Weakest letters: the italic figure 3 (0.67), K (one impression), and the italic & and G
  (one impression each). The & is placed by hand from its single impression (see
  DOCUMENTATION.md).

## Using the fonts

- The body is the measured line pitch. Set the fonts at about 24 pt to match the book at
  actual size; they also work as text at smaller sizes.
- Long s: type ſ (U+017F). The ligatures ſi, ſſ, ſſi, ſt, ff and fi, where a font has
  them, come from typing their letters (standard ligatures on).
- In Microsoft Word, Font > Advanced > Ligatures: All.
- The compositor often set a thin space before a comma or full stop. Up to version 1.2 the
  fonts carried that space; since 1.3 the comma and full stop sit close to the word. For the
  book's look, type a thin space (about a sixth of an em) before them.
- The typewriter apostrophe (') prints the book's ’.

## Installing

Download the fonts from the **Releases** page: one zip of TrueType fonts, one of OpenType,
each with installation notes. Install **one** of the two sets, not both: they share font
names.

- **Microsoft Word and Office: use `fonts/ttf/`** (TrueType outlines). Word on Windows does
  not lay out OpenType fonts with CFF outlines correctly.
- **Everything else (InDesign, Affinity, LibreOffice, macOS, the web): `fonts/`** (OpenType,
  CFF outlines). These are the reference versions.

## Repository

- `fonts/`: the four OpenType (CFF) fonts; `fonts/ttf/`: the same with TrueType outlines.
- `specimen/`: a specimen and the catalogue, with their Typst sources.
- `DOCUMENTATION.md`: the source, the attribution, the pipeline, decisions and checks.
- `EXTENDING.md`: how to rebuild the fonts or add pages.
- `scripts/`, `configs/`, `transcriptions/`: the complete pipeline (Python), the block
  settings and the hand-checked transcriptions; `start/saggi_italic/`: the italic's
  hand-checked starting templates.
- The scans are not redistributed: `scripts/fetch_sources.py` downloads the fifteen pages
  from the Münchener DigitalisierungsZentrum and cuts the exact blocks used.

## Why "Kis 1691"

The fonts are named after the punchcutter they are attributed to and the book they come
from. Kis's Amsterdam types are best known through the "Janson" revivals (Stempel,
Linotype, Monotype and others); these fonts are unrelated to any of them, and the Florence
founts are not the same punches as the Leipzig/Stempel "Janson" materials (see
DOCUMENTATION.md).

## Changes

- **1.3.1** (December 2026): the wide gap after the roman comma is closed. The W and w of the Impression roman had overlapping
  outlines, which could leave small gaps in cutting or engraving software; each is now one outline.
  The box shown for a missing character is an open box again, not a black one.
- **1.3** (December 2026): spacing repaired. The italic figures no longer overlap; the roman and italic
  comma and full stop, the roman apostrophe, B, M, P and R, and the italic r, v, M and è no longer stand loose or tight.
  W and w can be typed (two V's or v's set close), as can J in the roman (I), U in the italic (V) and the
  typewriter apostrophe. No existing letter changes shape. The x-height and capital height are now recorded in
  the fonts. These changes were made in the finished fonts, so a plain run of the scripts does not reproduce them.
- **1.2** (December 2026): six badly formed letters rebuilt in the regular fonts (roman O b e è, italic h n).
  Some averages had wrong letters, blotted or broken impressions among their copies; those copies are
  left out and the letter averaged again from the good ones, or taken from the only good one. No shape
  is invented. In the Impression fonts roman O e and italic h change. These letters were picked by hand
  and set into the finished fonts, so a plain run of the scripts does not reproduce them.
- **1.1** (December 2026): no more ink wedges where two strokes nearly meet. The tracing step that restores faint
  hairlines used to fill the narrow gap between close strokes, capping a stroke with a small
  diamond or joining two strokes. Seven letters (italic r u à ù, roman P b è) lose such a wedge; nothing else changes.
- **1.0** (December 2026): first release, the Saggi text roman and italic.

## Credits

Scans: **Bayerische Staatsbibliothek München**, Münchener DigitalisierungsZentrum
(`bsb10944270`; rights statement *No Copyright – Non-Commercial Use Only*, which applies to
the scans: they are not included here). Attribution after Harry Carter and George Buday,
"Nicholas Kis and the Janson types" (*Gutenberg-Jahrbuch* 1957).

Made with the same pipeline as [Caslon 1734](https://github.com/nathanmsolomon/caslon-1734),
[Colines Gros-romain](https://github.com/nathanmsolomon/colines-1531) and
[Christoffel 1768](https://github.com/nathanmsolomon/christoffel-1768).

## Licence

Fonts: [SIL Open Font License 1.1](OFL.txt), Reserved Font Name "Kis 1691".
Code and documentation: [MIT](LICENSE).
