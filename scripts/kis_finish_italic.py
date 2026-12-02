"""Two hand steps on the italic's final averages, run after the italic alignment and before the
build, then rebuild with --reuse:

  python -I -X utf8 scripts/run_size.py configs/saggi_italic.json
  python -I -X utf8 scripts/kis_finish_italic.py
  python -I -X utf8 scripts/run_size.py configs/saggi_italic.json --reuse

1. & : the only & in the six index blocks (p310, "ne , & uso") aligns too weakly (score 0.16 < 0.3)
   and is dropped from rounds 2-3. Its round-0 cut (one real impression, in the start set) is moved
   to the final baseline and placed as both the average and the impression.
2. F : its average carries a faint smudge from a neighbouring line; everything not joined to the
   letter itself is cleared (avg and inst).

Nothing is drawn: both glyphs stay real impressions. Idempotent.
"""
import json, os, sys
import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "configs", "saggi_italic.json"), encoding="utf-8"))
START = os.path.join(ROOT, C["start_avg"])
AVG = os.path.join(ROOT, "work", C["name"] + "_avg" + str(C.get("rounds", 3)))


def imread(p):
    # cv2.imread cannot open non-ASCII paths on Windows (the project folder is "Miklós Tótfalusi Kis")
    return cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_UNCHANGED)


def imwrite(p, im):
    ok, buf = cv2.imencode(".png", im)
    assert ok
    buf.tofile(p)


def main_component(im, grow=25):
    n, lab, st, _ = cv2.connectedComponentsWithStats((im > 20000).astype(np.uint8))
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((grow, grow), np.uint8)) > 0
    return np.where(keep, im, 0).astype(np.uint16)


def main():
    gs = json.load(open(os.path.join(START, "glyphs.json"), encoding="utf-8"))
    ga = json.load(open(os.path.join(AVG, "glyphs.json"), encoding="utf-8"))
    assert gs["up"] == ga["up"] and gs["width"] == ga["width"]
    # 1. the ampersand, re-based from the start set's baseline to the final one
    amp = imread(os.path.join(START, "avg_0026.png"))
    off = gs["base_row"] - ga["base_row"]
    H = ga["height"]
    canvas = np.zeros((H, ga["width"]), np.uint16)
    src0, dst0 = max(0, off), max(0, -off)
    n = min(amp.shape[0] - src0, H - dst0)
    canvas[dst0:dst0 + n] = amp[src0:src0 + n]
    lost = int(amp.sum()) - int(canvas.sum())
    assert lost <= 0.01 * int(amp.sum()), "the & would lose ink at the new baseline"
    canvas = main_component(canvas)
    for pre in ("avg", "inst"):
        imwrite(os.path.join(AVG, f"{pre}_0026.png"), canvas)
    ga["glyphs"]["0026"] = gs["glyphs"]["0026"]
    json.dump(ga, open(os.path.join(AVG, "glyphs.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # 2. the F, cleared of what is not joined to it
    for pre in ("avg", "inst"):
        p = os.path.join(AVG, f"{pre}_0046.png")
        if os.path.exists(p):
            imwrite(p, main_component(imread(p)))
    print("italic finished: & placed, F cleaned in", os.path.relpath(AVG, ROOT))


if __name__ == "__main__":
    main()
