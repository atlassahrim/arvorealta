#!/usr/bin/env python3
"""Measure a video: cuts, shots, loudness, colours, words, contact sheets.

    python3 -I _tools/video/measure.py VIDEO OUTDIR [--subs FILE.vtt|.srt] [--threshold 0.3]

Writes OUTDIR/measured.json and OUTDIR/sheet-NN.jpg. Everything in
measured.json is SEEN: read off the file, not judged. The judging
(style.json) is done afterwards by reading the sheets.
"""
import argparse, json, os, re, statistics, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path])
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v["avg_frame_rate"].split("/") if v else ("0", "1"))
    return {
        "duration_s": round(float(d["format"]["duration"]), 3),
        "width": v and v["width"], "height": v and v["height"],
        "fps": round(int(num) / int(den), 3) if v and int(den) else None,
        "video_codec": v and v["codec_name"],
        "audio_codec": a and a["codec_name"],
        "audio_channels": a and a.get("channels"),
        "size_mb": round(int(d["format"]["size"]) / 1e6, 2),
    }


def cuts(path, threshold):
    # scene score per frame; a cut is a frame whose score clears the threshold
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-an",
             "-vf", f"select='gt(scene,{threshold})',showinfo", "-f", "null", "-"])
    t = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    out = []
    for x in t:  # drop flicker: two "cuts" closer than 0.2 s are one
        if not out or x - out[-1] > 0.2:
            out.append(round(x, 3))
    return out


def shots_from(cut_times, duration):
    edges = [0.0] + cut_times + [duration]
    return [{"n": i + 1, "start": round(a, 3), "end": round(b, 3), "len": round(b - a, 3)}
            for i, (a, b) in enumerate(zip(edges, edges[1:])) if b - a > 0.04]


def shot_stats(shots, duration):
    L = [s["len"] for s in shots]
    q = []  # pacing: mean shot length in each quarter of the running time
    for k in range(4):
        a, b = duration * k / 4, duration * (k + 1) / 4
        inq = [s["len"] for s in shots if a <= (s["start"] + s["end"]) / 2 < b]
        q.append(round(statistics.mean(inq), 2) if inq else None)
    return {
        "shots": len(L),
        "cuts_per_minute": round((len(L) - 1) / duration * 60, 1),
        "mean_s": round(statistics.mean(L), 2),
        "median_s": round(statistics.median(L), 2),
        "min_s": round(min(L), 2), "max_s": round(max(L), 2),
        "under_1s": sum(1 for x in L if x < 1),
        "over_5s": sum(1 for x in L if x > 5),
        "mean_s_by_quarter": q,
    }


def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
             "-af", "ebur128=peak=true", "-f", "null", "-"])
    s = r.stderr
    if "Summary" not in s:
        return None
    s = s[s.rindex("Summary"):]
    g = lambda k: (m := re.search(k + r":\s+(-?[0-9.]+|-inf)", s)) and m.group(1)
    st = [float(x) for x in re.findall(r"S:\s*(-?[0-9.]+)", r.stderr)]
    st = [x for x in st if x > -70]
    return {
        "integrated_lufs": float(g("I")), "range_lu": float(g("LRA")),
        "true_peak_dbtp": float(g("Peak")),
        "short_term_p10_lufs": round(float(np.percentile(st, 10)), 1) if st else None,
        "short_term_p90_lufs": round(float(np.percentile(st, 90)), 1) if st else None,
    }


def frames(path, outdir, fps=1, width=160):
    d = os.path.join(outdir, "_frames")
    os.makedirs(d, exist_ok=True)
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path,
         "-vf", f"fps={fps},scale={width}:-2", os.path.join(d, "f%05d.png")])
    return sorted(os.path.join(d, f) for f in os.listdir(d))


def colours(frame_paths, k=6, seed=1):
    px = np.concatenate([np.asarray(Image.open(f).convert("RGB")).reshape(-1, 3)
                         for f in frame_paths]).astype(np.float32)
    rng = np.random.default_rng(seed)
    if len(px) > 200_000:
        px = px[rng.choice(len(px), 200_000, replace=False)]
    c = px[rng.choice(len(px), k, replace=False)]
    for _ in range(30):  # plain k-means in RGB, fixed seed so a rerun agrees
        lab = np.argmin(((px[:, None] - c[None]) ** 2).sum(-1), 1)
        new = np.array([px[lab == i].mean(0) if (lab == i).any() else c[i] for i in range(k)])
        if np.allclose(new, c, atol=0.5):
            break
        c = new
    share = np.bincount(lab, minlength=k) / len(lab)
    order = np.argsort(-share)
    lum = lambda rgb: 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    return [{"hex": "#%02X%02X%02X" % tuple(int(round(v)) for v in c[i]),
             "share": round(float(share[i]), 3),
             "luma": round(float(lum(c[i]) / 255), 2)} for i in order]


def brightness(frame_paths):
    m = [float(np.asarray(Image.open(f).convert("L")).mean() / 255) for f in frame_paths]
    s = [float(np.asarray(Image.open(f).convert("HSV"))[..., 1].mean() / 255) for f in frame_paths]
    return {"mean_luma": round(statistics.mean(m), 2), "mean_saturation": round(statistics.mean(s), 2)}


def parse_subs(path):
    """Words from a .vtt or .srt. YouTube auto-captions repeat each line as it
    rolls, so lines are de-duplicated against the previous cue."""
    raw = open(path, encoding="utf-8", errors="replace").read()
    cues = re.split(r"\n\s*\n", raw)
    ts = re.compile(r"(\d+):(\d\d):(\d\d)[.,](\d{3})\s*-->\s*(\d+):(\d\d):(\d\d)[.,](\d{3})")
    sec = lambda h, m, s, ms: int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000
    seen, words, spans = [], [], []
    for cue in cues:
        m = ts.search(cue)
        if not m:
            continue
        a, b = sec(*m.groups()[:4]), sec(*m.groups()[4:])
        lines = [re.sub(r"<[^>]+>", "", l).strip() for l in cue[m.end():].strip().splitlines()]
        lines = [l for l in lines if l]
        if lines:  # a cue on screen is speech time, even when its words repeat
            spans.append((a, b))
        for line in lines:
            if seen and line == seen[-1]:
                continue
            seen.append(line)
            words += re.findall(r"[\w'’-]+", line)
    if not seen:
        return None
    speech = sum(b - a for a, b in merge(spans))
    return {"words": len(words), "speech_s": round(speech, 1),
            "first_word_s": round(spans[0][0], 2),
            "text": " ".join(seen)}


def merge(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def sheets(path, shots, outdir, per=24, cols=6, w=320):
    font = ImageFont.truetype(FONT, 15)
    tmp = os.path.join(outdir, "_mid.png")
    files = []
    for p in range(0, len(shots), per):
        group = shots[p:p + per]
        tiles = []
        for s in group:
            mid = (s["start"] + s["end"]) / 2
            run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{mid:.3f}",
                 "-i", path, "-frames:v", "1", "-vf", f"scale={w}:-2", tmp])
            im = Image.open(tmp).convert("RGB")
            tiles.append((s, im.copy()))
        th = tiles[0][1].height + 22
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (w + 6) + 6, rows * (th + 6) + 6), (24, 24, 24))
        dr = ImageDraw.Draw(sheet)
        for i, (s, im) in enumerate(tiles):
            x, y = 6 + (i % cols) * (w + 6), 6 + (i // cols) * (th + 6)
            sheet.paste(im, (x, y + 22))
            dr.text((x + 2, y + 2), f"#{s['n']:03d}  {s['start']:.2f}s  {s['len']:.2f}s",
                    fill=(235, 235, 235), font=font)
        f = os.path.join(outdir, f"sheet-{p // per + 1:02d}.jpg")
        sheet.save(f, quality=88)
        files.append(os.path.basename(f))
    if os.path.exists(tmp):
        os.remove(tmp)
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("outdir")
    ap.add_argument("--subs"); ap.add_argument("--threshold", type=float, default=0.3)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    meta = probe(a.video)
    c = cuts(a.video, a.threshold)
    shots = shots_from(c, meta["duration_s"])
    fr = frames(a.video, a.outdir)
    out = {
        "source": os.path.basename(a.video), "meta": meta,
        "cut_threshold": a.threshold,
        "shot_stats": shot_stats(shots, meta["duration_s"]),
        "loudness": loudness(a.video) if meta["audio_codec"] else None,
        "colours_top6": colours(fr),
        "image": brightness(fr),
        "shots": shots,
    }
    if a.subs:
        w = parse_subs(a.subs)
        if w:
            w["wpm_over_speech"] = round(w["words"] / w["speech_s"] * 60, 1)
            w["wpm_over_runtime"] = round(w["words"] / meta["duration_s"] * 60, 1)
            out["words"] = w
    out["sheets"] = sheets(a.video, shots, a.outdir)
    for f in fr:
        os.remove(f)
    os.rmdir(os.path.dirname(fr[0])) if fr else None
    json.dump(out, open(os.path.join(a.outdir, "measured.json"), "w"), indent=2, ensure_ascii=False)
    s = out["shot_stats"]
    print(f"{meta['duration_s']} s · {s['shots']} shots · median {s['median_s']} s · "
          f"{s['cuts_per_minute']} cuts/min · sheets {len(out['sheets'])}")


if __name__ == "__main__":
    main()
