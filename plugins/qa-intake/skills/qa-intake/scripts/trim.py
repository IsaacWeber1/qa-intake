"""Cut a clip from a recording without re-encoding: every stream is copied, starting at the last keyframe at or
before --from (printed), so the clip keeps the original's quality and codec.

  docker run --rm --entrypoint python -v <dir>:/w notion-frames:1 /trim.py /w/<in> /w/<out.mp4> --from 10 --to 21.7"""
import argparse
import av

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--from", dest="t0", type=float, default=0.0)
ap.add_argument("--to", dest="t1", type=float, default=float("inf"))
a = ap.parse_args()

inp = av.open(a.src); v = inp.streams.video[0]
start = 0.0
for p in inp.demux(v):
    if p.pts is None: continue
    t = float(p.pts * v.time_base)
    if t > a.t0 + 0.005: break   # a keyframe's time can sit a hair above the second it marks
    if p.is_keyframe: start = t
inp.close()

inp = av.open(a.src); out = av.open(a.out, "w")
omap = {s.index: out.add_stream_from_template(s) for s in inp.streams if s.type in ("video", "audio")}
base = {}
for p in inp.demux(list(inp.streams)):
    if p.dts is None or p.stream.index not in omap: continue
    t = float(p.pts * p.stream.time_base)
    if t < start - 1e-6 or t > a.t1: continue
    b = base.setdefault(p.stream.index, p.dts)
    p.pts -= b; p.dts -= b; p.stream = omap[p.stream.index]
    out.mux(p)
out.close(); inp.close()
print(f"clip from {start:.3f}s" + (f" to {a.t1:.3f}s" if a.t1 != float("inf") else " to the end") + f" -> {a.out}")
