import argparse, json
from pathlib import Path
import numpy as np
import cv2

SIZE = 1000

def finish_sem(img, rng):
    # Crisp SEM appearance: only fine sensor grain.
    img = img.astype(np.float32)
    img += rng.normal(0, 0.75, img.shape)  # very light grain
    return np.clip(img, 0, 255).astype(np.uint8)

def draw_array(dst, x, y, w, h, pitch, rng, angle=0):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    a = np.deg2rad(angle)
    ca, sa = np.cos(a), np.sin(a)
    X = ca*xx + sa*yy
    Y = -sa*xx + ca*yy

    px = float(pitch)
    py = px * rng.uniform(0.985, 1.015)

    dx = np.abs((X + px/2) % px - px/2)
    dy = np.abs((Y + py/2) % py - py/2)

    # Crisp line width. No blur.
    lw = max(1.0, px * 0.095)

    vx = np.exp(-((dx/lw)**8))
    vy = np.exp(-((dy/lw)**8))

    bg = rng.uniform(72, 82)
    bright = rng.uniform(145, 165)

    region = np.full((h, w), bg, np.float32)
    region += (vx + vy) * (bright-bg) * 0.43

    # Small, clear intersections.
    gx = np.round(X/px)*px
    gy = np.round(Y/py)*py
    d = np.sqrt((X-gx)**2 + (Y-gy)**2)
    node = np.exp(-((d/max(0.8, px*0.14))**8))
    region += node * (bright-bg) * 0.18

    # Very small local manufacturing variation.
    region += rng.normal(0, 0.7, region.shape)

    dst[y:y+h, x:x+w] = np.clip(region, 0, 255).astype(np.uint8)

def make_search(rng):
    # 4x4 fields, but with deliberately LOWER cell density
    # than the previous version.
    img = np.full((SIZE, SIZE), 66, np.uint8)

    margin = 8
    gap = 30
    cols = rows = 4
    pw = (SIZE - 2*margin - 3*gap)//4
    ph = (SIZE - 2*margin - 3*gap)//4

    # Larger pitches = fewer, clearer cells.
    pitches = [
        24, 31, 35, 22,
        29, 38, 27, 34,
        25, 36, 32, 23,
        30, 26, 37, 28
    ]

    panels = []

    for i, pitch in enumerate(pitches):
        r, c = divmod(i, 4)
        x = margin + c*(pw+gap)
        y = margin + r*(ph+gap)

        draw_array(
            img, x, y, pw, ph, pitch, rng,
            angle=rng.uniform(-0.25, 0.25)
        )

        panels.append({
            "x": x, "y": y, "w": pw, "h": ph,
            "pitch": pitch
        })

    # Dark, sharp separators remain untouched.
    return finish_sem(img, rng), panels

def make_reference(rng, search_pitch):
    # Reference remains a fine structure, but not an excessively dense
    # artificial grid. Approximately 10x finer sampling.
    img = np.full((SIZE, SIZE), 68, np.uint8)

    pitch = max(2.2, search_pitch/10.0)

    draw_array(
        img, 0, 0, SIZE, SIZE, pitch, rng,
        angle=rng.uniform(-0.12, 0.12)
    )

    return finish_sem(img, rng)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="dataset")
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    root = Path(args.output)
    for name in ["search", "reference", "metadata"]:
        (root/name).mkdir(parents=True, exist_ok=True)

    with (root/"manifest.jsonl").open("w", encoding="utf-8") as mf:
        for i in range(args.count):
            rng = np.random.default_rng(args.seed + i*1009)

            search, panels = make_search(rng)

            target = int(rng.integers(0, len(panels)))
            p = panels[target]

            # Target annotation: a 100x100 search window.
            roi = 100
            gx = int(rng.integers(p["x"], p["x"]+p["w"]-roi+1))
            gy = int(rng.integers(p["y"], p["y"]+p["h"]-roi+1))

            reference = make_reference(rng, p["pitch"])

            sid = f"{i:06d}"
            sp = root/"search"/f"search_{sid}.png"
            rp = root/"reference"/f"reference_{sid}.png"
            mp = root/"metadata"/f"metadata_{sid}.json"

            cv2.imwrite(str(sp), search)
            cv2.imwrite(str(rp), reference)

            meta = {
                "pair_id": sid,
                "search_image": f"search/search_{sid}.png",
                "reference_image": f"reference/reference_{sid}.png",
                "search_size_px": [1000,1000],
                "reference_size_px": [1000,1000],
                "search_magnification": 10,
                "reference_magnification": 100,
                "magnification_ratio": 10,
                "ground_truth_box": [gx,gy,roi,roi],
                "target_panel": target,
                "search_pitch_px": p["pitch"],
                "reference_pitch_px": max(2.2,p["pitch"]/10),
                "crisp_render": True,
                "upscaling": False,
                "downsampling": False,
                "heavy_blur": False
            }

            mp.write_text(json.dumps(meta, indent=2), encoding="utf-8")
            mf.write(json.dumps(meta) + "\n")

    print(f"Generated {args.count} pairs in {root.resolve()}")

if __name__ == "__main__":
    main()
