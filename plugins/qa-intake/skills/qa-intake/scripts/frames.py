"""A timestamped contact sheet of a recording, so a recording can be looked at.

  docker run --rm -v <dir>:/w notion-frames:1 /w/<recording> /w/<sheet.png> --motions [--threshold 1.5]
  docker run --rm -v <dir>:/w notion-frames:1 /w/<recording> /w/<sheet.png> --step 0.1 [--from 2.9 --to 4.9]

--motions finds each stretch where the screen moves (consecutive frames differing by more than the threshold: mean
absolute difference of a small greyscale copy, 0-255; pauses under --gap seconds are one motion) and keeps, per motion,
the frame just before it, its middle, and the frame where it settles — plus the first and last frames. It prints each
motion's start and end, which a --step pass over that window then reads closely. --step samples at a fixed interval."""
import argparse
import av
from PIL import Image, ImageChops, ImageDraw, ImageStat

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--step", type=float); g.add_argument("--motions", action="store_true")
ap.add_argument("--threshold", type=float, default=1.5)
ap.add_argument("--gap", type=float, default=0.12)
ap.add_argument("--from", dest="t0", type=float, default=0.0)
ap.add_argument("--to", dest="t1", type=float, default=float("inf"))
ap.add_argument("--cols", type=int, default=8)
a = ap.parse_args()

c = av.open(a.src); v = c.streams.video[0]
print("codec", v.codec_context.name, v.codec_context.width, "x", v.codec_context.height,
      "dur", round(c.duration / 1e6, 2), "s", "fps", round(float(v.average_rate), 1))

def thumb(im):
    im = im.copy(); im.thumbnail((240, 520)); return im

frames, kept = [], []          # frames: (t, thumbnail, diff from previous frame)
nxt, last_small = a.t0, None
for f in c.decode(v):
    t = float(f.pts * v.time_base)
    if t < a.t0: continue
    if t > a.t1: break
    im = f.to_image()
    if a.step:
        if t + 1e-6 >= nxt: kept.append((t, thumb(im), "")); nxt += a.step
        continue
    small = im.convert("L").resize((64, 128))
    d = 0.0 if last_small is None else ImageStat.Stat(ImageChops.difference(small, last_small)).mean[0]
    last_small = small
    frames.append((t, thumb(im), d))

if a.motions:
    segs, cur = [], None
    for i, (t, _, d) in enumerate(frames):
        if d > a.threshold:
            if cur and t - frames[cur[1]][0] <= a.gap: cur[1] = i
            else:
                if cur: segs.append(cur)
                cur = [i, i]
    if cur: segs.append(cur)
    pick = {0: "first", len(frames) - 1: "last"}
    for n, (s, e) in enumerate(segs, 1):
        pick.setdefault(max(s - 1, 0), f"m{n} before")
        pick.setdefault((s + e) // 2, f"m{n} mid")
        pick.setdefault(min(e + 1, len(frames) - 1), f"m{n} settled")
    kept = [(frames[i][0], frames[i][1], lab) for i, lab in sorted(pick.items())]
    print("motions", len(segs), "|", " ".join(f"m{n}:{frames[s][0]:.2f}-{frames[e][0]:.2f}" for n, (s, e) in enumerate(segs, 1)))

W, H = kept[0][1].size; cols = a.cols; rows = (len(kept) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 16)), "white"); dr = ImageDraw.Draw(sheet)
for i, (t, im, lab) in enumerate(kept):
    x, y = (i % cols) * W, (i // cols) * (H + 16)
    sheet.paste(im, (x, y + 16)); dr.text((x + 4, y + 2), f"{t:5.2f}s {lab}", fill="black")
sheet.save(a.out)
print("frames", len(kept), "->", a.out)
