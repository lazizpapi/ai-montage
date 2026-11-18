"""Pre-cut the clusag talk into vertical reel sources (files/clusag_reels_plan.md).

usage: python cut.py [r ...]          (no args: all 8)

For reel r it takes the planned windows of sources/claude-usage/clusag.mp4 (3840x2160, 29.97), keeps every word whose
start falls inside a window (word times = the clusag1-5 MMS transcripts + each part's offset), splits a window into
runs wherever he pauses longer than GAP, and keeps each run from PRE before its first word to POST after its last
(never more than half the pause). Runs are frame-quantised; the audio is cut on the same frame boundaries with 6 ms
fades, so A/V stay locked.

Video: a full-height strip x 945..2835 of the 4K frame (1890x2160), scaled to 1680x1920, so the renderer can frame
his head per shot (he sways x 1340..2420 in the 4K) for both the split window and his full shot (1080 of the 1680).

Writes sources/REELS/clusag/r<r>.mp4 (x264 CRF 14 + AAC), r<r>_voice.wav (the cut voice, 48 kHz stereo, for the
final mux), r<r>_transcript.txt (remapped, same format as the MMS transcripts) and r<r>_cuts.json.
"""
import json
import math
import os
import re
import subprocess
import sys
import wave

import numpy as np

SP = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(SP, "..", ".."))
SRC = f"{ROOT}/sources/claude-usage/clusag.mp4"
OUT = f"{ROOT}/sources/REELS/clusag"
FPS = 30000 / 1001
SR = 48000
OFF = {1: 0.0, 2: 142.51, 3: 310.74, 4: 451.22, 5: 612.88}
CROP_W, CROP_X = 1890, 945
OW, OH = 1680, 1920
GAP, PRE, POST = 0.40, 0.10, 0.14
FADE = int(0.006 * SR)
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"

# absolute windows (s) in clusag.mp4; a word belongs to a window if it starts inside it
REELS = {
    1: [(0.0, 16.7), (90.0, 104.4), (123.0, 142.4)],            # 11x + the Edit button
    2: [(145.51, 192.61)],                                      # new chat
    3: [(195.61, 238.91)],                                      # one prompt, all tasks
    4: [(267.61, 279.41), (279.71, 310.61)],                    # Projects
    5: [(321.84, 350.09), (385.54, 413.64)],                    # morning "salom" + cron
    6: [(414.74, 451.14)],                                      # connectors
    7: [(453.42, 464.12), (543.72, 547.22), (571.42, 612.82)],  # model + effort
    8: [(615.98, 653.48)],                                      # peak hours
}


def ts(s):
    m, r = s.split(":")
    return int(m) * 60 + float(r)


def load_words():
    words = []      # (abs start, abs end, text, sentence key)
    for p in range(1, 6):
        sid = None
        for ln in open(f"{SP}/../clusag{p}/transcript.txt", encoding="utf-8"):
            ln = ln.rstrip("\n")
            if ln.startswith("## "):
                sid = (p, ln)
                continue
            m = re.match(r"^\[(\d+:[\d.]+)–(\d+:[\d.]+)\] (.+)$", ln.strip())
            if m:
                words.append((OFF[p] + ts(m[1]), OFF[p] + ts(m[2]), m[3], sid))
    words.sort(key=lambda w: w[0])
    return words


def fmt(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def plan(r, words):
    runs = []       # dicts: f0, f1 (source frames, f1 exclusive), words (indices), section
    for si, (a, b) in enumerate(REELS[r]):
        idx = [i for i, w in enumerate(words) if a <= w[0] < b]
        groups = [[idx[0]]]
        for i in idx[1:]:
            if words[i][0] - words[groups[-1][-1]][1] > GAP:
                groups.append([i])
            else:
                groups[-1].append(i)
        for g in groups:
            i0, i1 = g[0], g[-1]
            gb = words[i0][0] - words[i0 - 1][1] if i0 > 0 else 1.0
            ga = words[i1 + 1][0] - words[i1][1] if i1 + 1 < len(words) else 1.0
            t0 = words[i0][0] - min(PRE, max(0.0, gb) / 2)
            t1 = words[i1][1] + min(POST, max(0.0, ga) / 2)
            runs.append({"f0": max(0, int(math.floor(t0 * FPS))), "f1": int(math.ceil(t1 * FPS)), "words": g, "section": si})
    return runs


def gray(path, f, n, crop=True):
    """n frames from frame f at 210x240 grey (fast seek; lands frame-exact)"""
    vf = (f"crop={CROP_W}:2160:{CROP_X}:0," if crop else "") + "scale=210:240,format=gray"
    raw = subprocess.run([FFMPEG, "-v", "error", "-ss", f"{max(0.0, (f - 0.3) / FPS):.4f}", "-i", path,
                          "-frames:v", str(n), "-vf", vf, "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 240, 210).astype(np.float32)


JUMP = 14.0      # mean |dY| between consecutive frames: talking 2-9, his jump cuts 20-35


AUD = None


def frame_db(f):
    """the source audio level over frame f"""
    s, e = round(f * SR / FPS), round((f + 1) * SR / FPS)
    x = AUD[s:e].mean(1)
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)


QUIET = -38.0    # dB: below this a frame is silence (his voice sits around -15)


def quiet_stretches(lo, hi):
    """[(s, e), …] runs of silent frames in [lo, hi)"""
    out, s = [], None
    for f in range(lo, hi):
        q = frame_db(f) < QUIET
        if q and s is None:
            s = f
        if not q and s is not None:
            out.append((s, f))
            s = None
    if s is not None:
        out.append((s, hi))
    return out


def refine_joints(runs):
    """MMS word edges drift by up to 0.25 s, so cutting a pause on the word times can clip a word (r2 "hali").
    Put every pause cut inside the real silence (keep 3 silent frames each side), or merge the runs if there's
    no silence of 6+ frames. Section edges: start just before the speech onset, end just after it stops."""
    out = [dict(runs[0])]
    for b in runs[1:]:
        a, b = out[-1], dict(b)
        if b["section"] != a["section"]:
            out.append(b)
            continue
        st = [x for x in quiet_stretches(a["f1"] - 10, b["f0"] + 10) if x[1] - x[0] >= 6]
        if not st:
            print(f"  merge {a['f1']}|{b['f0']} (no real pause)")
            a["f1"], a["words"] = b["f1"], a["words"] + b["words"]
            continue
        s, e = max(st, key=lambda x: x[1] - x[0])
        a["f1"], b["f0"] = s + 3, e - 3
        if b["f0"] - a["f1"] < 2:
            print(f"  merge {a['f1']}|{b['f0']} (pause too short to cut)")
            a["f1"], a["words"] = b["f1"], a["words"] + b["words"]
            continue
        out.append(b)
    for i, rn in enumerate(out):
        first = i == 0 or out[i - 1]["section"] != rn["section"]
        last = i == len(out) - 1 or out[i + 1]["section"] != rn["section"]
        if first and frame_db(rn["f0"]) >= QUIET:
            st = [x for x in quiet_stretches(rn["f0"] - 10, rn["f0"] + 4) if x[1] - x[0] >= 3]
            if st:
                print(f"  start {rn['f0']} -> {st[-1][1] - 2} (into the silence before the word)")
                rn["f0"] = st[-1][1] - 2
        if last and frame_db(rn["f1"] - 1) >= QUIET:
            st = [x for x in quiet_stretches(rn["f1"] - 4, rn["f1"] + 10) if x[1] - x[0] >= 3]
            if st:
                print(f"  end {rn['f1']} -> {st[0][0] + 3} (out into the silence after the word)")
                rn["f1"] = st[0][0] + 3
    return out


def snap_runs(runs, words):
    """a run must not start just before (or end just after) one of his own jump cuts: that leaves a flash of the
    other shot. Move the edge onto the jump when it stays clear of the words, or (up to 10 frames) when the audio
    from the jump on is still silent: MMS sometimes puts a word's start 0.2 s early (r2 "Har")."""
    for rn in runs:
        w0 = words[rn["words"][0]][0] * FPS
        w1 = words[rn["words"][-1]][1] * FPS
        g = gray(SRC, rn["f0"], 11)
        for k in range(1, len(g)):
            quiet = AUD is not None and max(frame_db(rn["f0"] + k), frame_db(rn["f0"] + k + 1)) < -40
            if np.abs(g[k] - g[k - 1]).mean() > JUMP and (rn["f0"] + k <= w0 + 1 or quiet):
                print(f"  snap start {rn['f0']} -> {rn['f0'] + k} (jump cut)")
                rn["f0"] += k
                break
        g = gray(SRC, rn["f1"] - 7, 7)
        for k in range(len(g) - 1, 0, -1):
            if np.abs(g[k] - g[k - 1]).mean() > JUMP and rn["f1"] - 7 + k >= w1 - 1:
                print(f"  snap end {rn['f1']} -> {rn['f1'] - 7 + k} (jump cut)")
                rn["f1"] = rn["f1"] - 7 + k
                break
    return runs


def shots(path, n):
    """every frame of the cut where a new shot starts (his jump cuts and our joints)"""
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", path, "-vf", "scale=210:240,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(-1, 240, 210).astype(np.float32)
    d = np.abs(np.diff(g, axis=0)).mean((1, 2))
    return [int(i + 1) for i in np.where(d > JUMP)[0]], [round(float(x), 1) for x in d]


def load_audio():
    cache = f"{SP}/clusag_48k.f32"
    if not os.path.exists(cache):
        subprocess.run([FFMPEG, "-v", "error", "-y", "-i", SRC, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", cache],
                       check=True)
    return np.fromfile(cache, np.float32).reshape(-1, 2)


def cut_audio(runs, aud):
    parts = []
    for k, rn in enumerate(runs):
        a0, a1 = round(rn["f0"] * SR / FPS), round(rn["f1"] * SR / FPS)
        x = aud[a0:a1].copy()
        ramp = np.linspace(0, 1, FADE, dtype=np.float32)[:, None]
        if k > 0:
            x[:FADE] *= ramp
        if k < len(runs) - 1:
            x[-FADE:] *= ramp[::-1]
        parts.append(x)
    return np.concatenate(parts)


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).round().astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def cut_video(r, runs, wav):
    inputs, graph, labels = [], [], []
    secs = sorted({rn["section"] for rn in runs})
    for n, si in enumerate(secs):
        rs = [rn for rn in runs if rn["section"] == si]
        fs0 = rs[0]["f0"]
        dur = (rs[-1]["f1"] - fs0) / FPS + 1.0
        inputs += ["-ss", f"{max(0.0, (fs0 - 0.3) / FPS):.4f}", "-t", f"{dur:.3f}", "-i", SRC]
        if len(rs) > 1:
            graph.append(f"[{n}:v]split={len(rs)}" + "".join(f"[s{n}_{j}]" for j in range(len(rs))))
            srcs = [f"[s{n}_{j}]" for j in range(len(rs))]
        else:
            srcs = [f"[{n}:v]"]
        for j, rn in enumerate(rs):
            lab = f"[v{len(labels)}]"
            graph.append(f"{srcs[j]}trim=start_frame={rn['f0'] - fs0}:end_frame={rn['f1'] - fs0},"
                         f"setpts=PTS-STARTPTS{lab}")
            labels.append(lab)
    graph.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,crop={CROP_W}:2160:{CROP_X}:0,"
                 f"scale={OW}:{OH}:flags=lanczos,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709[v]")
    na = len(secs)
    cmd = [FFMPEG, "-v", "error", "-y", *inputs, "-i", wav, "-filter_complex", ";".join(graph),
           "-map", "[v]", "-map", f"{na}:a", "-r", "30000/1001", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
           "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", f"{OUT}/r{r}.mp4"]
    subprocess.run(cmd, check=True)


def write_transcript(r, runs, words):
    lines = ["# clusag reel cut (cut.py): MMS word times from clusag1-5, remapped onto the cut", ""]
    pos = 0          # output frame where the run starts
    remap = {}
    joints = []
    for k, rn in enumerate(runs):
        if k > 0:
            joints.append(round(pos / FPS, 4))
        for i in rn["words"]:
            s, e, txt, sid = words[i]
            d = pos / FPS - rn["f0"] / FPS
            remap[i] = (max(0.0, s + d), max(0.06, e + d))     # MMS can put the first word before the cut
        rn["out_f0"] = pos
        pos += rn["f1"] - rn["f0"]
    order = [i for rn in runs for i in rn["words"]]
    cur = None
    block = []

    def flush():
        if block:
            s0, e1 = remap[block[0]][0], remap[block[-1]][1]
            lines.append(f"## [{fmt(s0)}–{fmt(e1)}] " + " ".join(words[i][2] for i in block))
            for i in block:
                lines.append(f"[{fmt(remap[i][0])}–{fmt(remap[i][1])}] {words[i][2]}")
            lines.append("")
    for i in order:
        if words[i][3] != cur:
            flush()
            block = []
            cur = words[i][3]
        block.append(i)
    flush()
    open(f"{OUT}/r{r}_transcript.txt", "w", encoding="utf-8").write("\n".join(lines))
    return pos, joints


def main(which):
    os.makedirs(OUT, exist_ok=True)
    global AUD
    words = load_words()
    aud = load_audio()
    AUD = aud
    for r in which:
        runs = snap_runs(refine_joints(plan(r, words)), words)
        nf, joints = write_transcript(r, runs, words)
        x = cut_audio(runs, aud)
        wav = f"{OUT}/r{r}_voice.wav"
        write_wav(wav, x)
        cut_video(r, runs, wav)
        sec_joints = [round(rn["out_f0"] / FPS, 4) for k, rn in enumerate(runs) if k and rn["section"] != runs[k - 1]["section"]]
        shot_f, _ = shots(f"{OUT}/r{r}.mp4", nf)
        info = {"reel": r, "frames": nf, "seconds": round(nf / FPS, 3), "crop": [CROP_X, 0, CROP_W, 2160],
                "scale": OW / CROP_W, "size": [OW, OH], "joints": joints, "section_joints": sec_joints,
                "shot_starts": shot_f,
                "runs": [{"src_f0": rn["f0"], "src_f1": rn["f1"], "out_f0": rn["out_f0"],
                          "first": words[rn["words"][0]][2], "last": words[rn["words"][-1]][2]} for rn in runs]}
        json.dump(info, open(f"{OUT}/r{r}_cuts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        src_len = sum(b - a for a, b in REELS[r])
        print(f"r{r}: {len(runs)} runs, {nf} frames = {nf / FPS:.2f} s (windows {src_len:.1f} s); "
              f"joints {joints}", flush=True)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(REELS))
