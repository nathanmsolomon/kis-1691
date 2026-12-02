# Extending Kis 1691

How to rebuild the fonts or add pages. Read DOCUMENTATION.md first: its rule (measure,
never invent) decides what may go into a font.

## Setup

- Python 3.12+ and `pip install numpy opencv-python pillow fonttools potracer scipy`.
  The `.sh` scripts need a POSIX shell (Git Bash on Windows).
- `python -I -X utf8 scripts/fetch_sources.py` downloads the fifteen pages used from the
  Münchener DigitalisierungsZentrum (about 20 MB) into `sources/raw/bsb10944270/` and cuts
  every block into `work/blocks/`. `--all` fetches all 320 canvases.
- Typst, for the catalogue and specimen.

All intermediate data goes to `work/` (not in the repository): aligned letter crops
(`work/<face>_al_p<copy>/`), averages (`work/<face>_avg3/`: avg_/std_/inst_<glyph>.png,
glyphs.json, metrics.json) and run results (`work/<face>_result.json`).

## Rebuild

```sh
python -I -X utf8 scripts/run_size.py configs/saggi_roman.json
python -I -X utf8 scripts/run_size.py configs/saggi_italic.json
python -I -X utf8 scripts/kis_finish_italic.py          # the & and the F (DOCUMENTATION 4.2)
python -I -X utf8 scripts/run_size.py configs/saggi_italic.json --reuse
python -I -X utf8 scripts/make_ttf.py fonts/ttf fonts/*.otf
```

`--reuse` keeps the alignment and redoes only the merge, spacing and build. The builds
write `fonts/KisSaggi*.otf` (the working name); the published files are those renamed to
"Kis 1691" (DOCUMENTATION.md section 7). The italic starts from `start/saggi_italic/`
(`start_avg` in its config).

Check a build with an overlay proof (the italic against its upright build):

```sh
python -I -X utf8 scripts/proof.py fonts/KisSaggi-Roman.otf work/blocks/saggi_roman_p086.png work/saggi_roman_al_p3 198.1 proof.png
python -I -X utf8 scripts/proof.py work/saggi_italic_upright.otf work/blocks/saggi_italic_p310.png work/saggi_italic_al_p4 197.4 proof.png
```

## Add pages

The book has about 7,800 lines of the text roman; most of the 320 canvases are usable. The
MDZ full-text OCR (`https://api.digitale-sammlungen.de/ocr/bsb10944270/<canvas>`, hOCR)
finds pages with a wanted letter and drafts a transcription.

1. Add a block to `configs/blocks.json` (copy an entry of the same face: `src`, a `box` of
   12 lines in sheet px, `ppi` 255, `rotate` auto, `slant` 18.0 for the italic, `out`).
   Blank running-head fragments at the top with `blank_post`; do not blank the bottom, where
   the last line's descenders are.
2. Transcribe it by eye (`transcriptions/saggi_<face>_p<canvas>.txt`), with the conventions in
   DOCUMENTATION.md 3.2. `{LIG:<word>}` must hold the word's own letters.
3. Add it as a copy in the face's config (`trans`, `images`, `boxes`, all keyed by copy
   number) and rebuild.
4. Compare the fidelity, the glyph checks and a contact sheet of the averages with the
   previous build. Keep the page only if the letters get better by eye.

Wanted: italic capitals (B D E H I L N O P Q R S), more roman K, H, B, P, U, V, and the
figures in roman text. The side-note italic and the 16 pt table founts are further founts
that the survey found, not yet built.

**Never** draw a letter, borrow it from another fount or size, or adapt another letter.
