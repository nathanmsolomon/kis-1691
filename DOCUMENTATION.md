# Kis 1691: processes and materials

## 1. Aim

Fonts rebuilt from the text roman and italic of Lorenzo Magalotti's *Saggi di naturali
esperienze fatte nell'Accademia del Cimento* (Florence: Giovanni Filippo Cecchi, 1691), a
folio whose types are attributed to Nicholas Kis (Miklós Tótfalusi Kis, 1650–1702).

The fonts are measured, not drawn. Every letter shape is the registered average of real
impressions in the book, and the sidebearings are solved from the distances between
printed neighbours, with the repairs of section 4.3. The same pipeline made Caslon 1734, Colines Gros-romain and Christoffel
1768 (github.com/nathanmsolomon).

**The rule: measure, never invent.** A letter is in a font only when real impressions of
it exist in the harvested blocks. Nothing is borrowed from another size or face, and
nothing is drawn or completed by hand. A letter the blocks do not show is missing here.
Two glyphs needed a hand step on real impressions (section 4.2); neither was drawn.

## 2. Materials

### 2.1 The copy

Bayerische Staatsbibliothek München, Münchener DigitalisierungsZentrum `bsb10944270`
(IIIF, colour, 320 canvases of about 2600 × 4050 px). The rights statement is *No Copyright –
Non-Commercial Use Only* (NoC-NC 1.0) for the scans, which are therefore not redistributed:
`scripts/fetch_sources.py` downloads the fifteen pages used. Canvas numbers below are the
manifest's, 1-based.

**Resolution is an estimate.** The MDZ gives no ppi. The blocks are scaled as if the scan
were 255 ppi (a folio about 40 cm tall) to the pipeline's 600 ppi working scale, so the
bodies in pt (line pitch 23.8 pt roman, 23.7 pt italic) carry that uncertainty, perhaps
±10%. A modern Hungarian account (Atlantisz) names the text size 18 pt Parangon; the line
pitch includes any leading, and the leaf has not been measured. The fonts' proportions do not depend on this: 1000 units are
the measured line pitch.

Two Google scans of other copies (Internet Archive `bub_gb_FjqEG6f2P2AC`,
`bub_gb_Qzz8erMAvasC`) were surveyed but not used: their resolution is too low.

### 2.2 Attribution

Harry Carter and George Buday ("Nicholas Kis and the Janson types", *Gutenberg-Jahrbuch*
1957; Hungarian version in *Magyar Könyvszemle* 1969, pp. 136–157) show that Cecchi's new
press bought punches, matrices and equipment from Holland, and that Kis wrote in his
*Mentség* (1698) that the Grand Duke of Tuscany had ordered a complete letter-cutting
outfit from him. They find the Florence types **very like the Janson types but not the
same**: narrower, lighter and more precisely cut. So these founts are attributed to Kis,
but they are not the Leipzig/Stempel "Janson" punches, and they were not checked against
Stempel castings. D. B. Updike (*Printing Types*, 1922, vol. 1 fig. 119) shows the Saggi
without naming the cutter.

### 2.3 The founts

A survey of all 320 pages (`fount_census.py`, 12,045 lines in 26 clusters) found the main
text roman (about 7,800 lines), a text italic of the same size (used in the index and in
tables of results), a small italic for side notes, a 16 pt roman and italic in tables, and
capitals in several sizes. The two text founts are the largest and sharpest and are the
ones built here.

| Font | Blocks (canvas) | Lines |
|---|---|---|
| Roman | 18, 48, 55, 86, 155, 195, 236, 242, 246 (main text; 155 has two lines of text-size capitals, 236/195/55 add H I K L O Q T V) | 9 × 12 |
| Italic | 300, 301, 302, 303, 310, 311 (the index) | 6 × 12 |

## 3. Pipeline

1. **Blocks.** `scripts/fetch_sources.py` downloads the pages and cuts every block
   (`configs/blocks.json`) with `prep_block.py`: crop, scale 255 → 600 ppi, deskew, and for
   the italic a shear of 18° upright (one slant for all six blocks). Running-head fragments
   at the top of a block are blanked (`blank_post`).
2. **Transcription.** `transcriptions/saggi_<face>_p<canvas>.txt`, drafted from the MDZ
   OCR and checked by eye line by line against the scan (the OCR modernises some long s).
   Ligature sorts are in braces (`{ſi}`, `{ſt}`, `{ſſ}`, `{ſſi}`, `{fi}`, `{ff}`); the
   apostrophe is ’. `{LIG:<word>}` marks a word with a sort the pipeline has no name for or a
   doubtful reading: alignment places it so its neighbours stay in step, and the build drops
   it. It must hold the word's real letters, because word breaks are fitted to word widths
   (`width_cuts`, `word_cuts.py`).
3. **Build.** `scripts/run_size.py configs/saggi_<face>.json`: segmentation (roman) or
   starting templates (italic), alignment of every word to its transcription in three
   rounds, registration and averaging of each letter's impressions, spacing from printed
   neighbours, the OpenType build, a fidelity measure and automatic glyph checks. The
   italic is traced upright and leaned back 18° in the build.

## 4. Decisions

### 4.1 Roman

Nine blocks. The first five give the lower case and most capitals; four more (canvases 236,
195, 55, 155) were chosen with the MDZ OCR for the capitals the text rarely uses. Words set
nearly solid are transcribed as one word. A stray sort after "primi" on canvas 195 is
`{LIG:a}`, and "macie" on canvas 48 is a `{LIG:…}` word (doubtful sorts). Bottom-of-block
blanking was removed after it clipped the descenders of the last line.

### 4.2 Italic

- **Slant.** The blocks are sheared 18° upright before tracing; the build leans the
  outlines back by the same angle.
- **Starting templates** (`start/saggi_italic/`, config keys `skip_segment` and
  `start_avg`). Gap segmentation cut "qu" as one q, and later rounds kept the error, so
  round 1 starts from an earlier final average in which q is trimmed at the gap before u's
  first stroke. Round s, &, F, G, V and è were added from a round-0 average of all six
  blocks, re-based to the same baseline. These templates only start the alignment: the
  final shapes are averaged again from the aligned impressions.
- **The &** occurs once (canvas 310, "ne , & uſo"). It aligns too weakly to be kept
  (score 0.16 against a threshold of 0.3), so `scripts/kis_finish_italic.py` places its
  single round-0 impression as the final glyph, at the final baseline, then the fonts are
  rebuilt with `--reuse`. It is one real impression, not an average.
- **The F** average carried a faint smudge from the line below; the same script clears
  everything not joined to the letter.
- **Figures.** The index sets **roman** oldstyle figures in italic text (the fount has no
  italic figures), so the italic font's figures are upright roman figures.
- **Sorts without names**, kept out as `{LIG:<word>}`: a swash B, the ſs ligature
  (Oßervazione, poßano), and a looped ſt distinct from the plain ſt (Antipariſtaſi,
  rimaſte). The one italic E (canvas 310) segmented badly and is left out.

### 4.3 Spacing repairs and stand-ins (version 1.3)

- **Repaired spacing.** Letters with few or misleading printed neighbours were loose or overlapped. The
  roman B M P R and the italic r v M were respaced to agree with the rest of their font, è was given the
  right side of e, and the italic figures were given equal white on both sides.
- **Comma and full stop.** The compositor often set a thin space before them, and the solved spacing
  included it (about a sixth of an em in the roman). That space is not part of the sort, so it was taken out.
  The wide gap on the right of the roman comma was closed in 1.3.1.
- **Stand-ins.** W and w are two V's or v's set close; J prints I in the roman and U prints V in the
  italic, as printers did. The italic has no I, so it has no J. ' prints ’.
- These changes were made in the finished fonts; a plain run of the scripts does not reproduce them.

## 5. Checks

- **Fidelity**: the median IoU between each font glyph and its printed impressions, against
  the IoU of the impressions with each other: roman 0.886 (0.848), italic 0.878 (0.829).
  Lowest: roman è, à 0.82; italic 3 0.67 (a roman figure set in italic), A 0.81.
- **Spacing** (as solved, before the repairs of 4.3): roman 3,106 of 3,152 printed pairs fitted, rms 2.58 px at 600 ppi; italic
  1,685 of 1,789, rms 1.96 px.
- **Glyph checks** (`check_glyphs.py`), flags at release: roman Q (its long tail; correct)
  and à (a known false alarm); italic & (one impression) and ſſi (narrower than its letters:
  a false alarm, the sort is cast tight).
- **Overlay proofs** (`proof.py`): each font set over its own block, word by word. Italic
  canvas 310: IoU 0.629 with no offset.
- **Eye review**: contact sheets of every font's averages and of each new capital.

## 6. What each font contains

See the catalogue (`specimen/Kis1691_catalogue.pdf`) for every glyph with its impression
count.

- **Roman (60 glyphs, plus the stand-ins W w):** a–z without j k w x y; A–V without J; à è ì ò ù; ſ ſi ſſ ſſi ſt fi;
  , . ; : ? - ’. No figures.
- **Italic (54 glyphs, plus the stand-ins W w):** a–z without j k w x y; A C F G M T V; à è ò ù; ſ ſi ſſi ſt ff fi; &;
  0–9 (roman); , . ; - ’.

### Known weak glyphs

- Italic 3 (0.67): few impressions, set in italic text from the roman fount.
- Roman K (one impression), H B P U V (two or three).
- Italic & and G: one impression each.

## 7. Names

Published as **Kis 1691**, after the punchcutter the founts are attributed to and the
book. The many "Janson" fonts are revivals of Kis's Amsterdam types from the Leipzig and
Stempel materials; these fonts are unrelated to them. The working files in the pipeline use
the name "Kis Saggi" (`fonts/KisSaggi*.otf`); the release step renames them.
