"""5cld (sources/Claude-Course/5cld.mp4, 16.85 s, 3840x2160 29.97 fps): Claude course, Projects (goes on from 4cld).

The clusag look on the clusag kit (../clusag_kit/kit.py), as 1cld: Claude's cream page, ink, one orange; Source Serif 4 + Inter.

  B1  0.00-13.71   opens on 4cld's held last page (four chats: "1-chat" Biologiya + three "Yangi chat"); the three new chats
                   are struck on "ochmaysiz" and leave; Claude's orange folder "Biologiya" lands, the 1-chat slides into it,
                   the camera dives into the folder on "kirasiz" -> claude.ai Projects: "Biologiya" (sohangiz) and
                   "Ish proyekti" (ishingiz); the cursor picks Biologiya and opens three more chats inside it (each with the
                   book and the files); its book, 4 files and 4 chats fly into a "Kontekst" box; Claude lands on it and holds it
                   (an orange frame, ✓). His face comes back on the jump cut at 13.71
  F1  13.75-16.75  right of the head: "Proyekt haqida / umumiy maʼlumot" word by word, ✓ on "ega boʻladi"; it leaves before
                   the end (16.30), since 6cld opens on his plain face

4cld's last page: `render.py held4` renders 4cld's last frame with 4cld's own render.py (or a stand-in drawn here from 4cld's
hand-over note while that file doesn't exist), and cuts its cards and its New chat pill into sprites with their shadows as alpha
(assets/held4_*.png + held4.json), so 5cld's first frame is 4cld's last and the cards can move on their own.

usage: render.py held4 | preview t1 t2 ... | sheet NAME t1 t2 ... | still t | full OUT.mp4 [f0 f1]
"""
import importlib.util
import json
import math
import os
import subprocess
import sys

SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(SP), "clusag_kit"))
import kit                      # noqa: E402
from kit import *               # noqa: E402,F401,F403

SP = os.path.dirname(os.path.abspath(__file__))     # `import *` brought the kit's own SP
kit.use(SP)
WORK = os.path.dirname(SP)
ROOT = os.path.dirname(WORK)
SRC = f"{ROOT}/sources/Claude-Course/5cld.mp4"
try:
    import imageio_ffmpeg
    FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
except ImportError:
    FFMPEG = "ffmpeg"
NFRAMES = 505
END = NFRAMES / FPS

# ---------------------------------------------------------------- timeline (seconds, words from transcript.txt)
OPEN_HELD = True                # open on 4cld's held last page (4cld ends on it); False: his face, then a window-in at 0.30
TIN, TOUT = 0.78, 0.55
B1 = (0.00 if OPEN_HELD else 0.30, 13.71)       # ends on his jump cut (frame 411)

# "Va shu bilan, siz har doim yangi chat ochmaysiz-da, prosto oʻsha proyektning ichiga kirasiz,"
Y_IN = [0.86, 1.06, 1.22]       # "har doim yangi" (only when not OPEN_HELD: the three new chats land)
STRIKE = 1.60                   # "ochmaysiz"           a red strike across each new chat
Y_OUT = 2.22                    # "prosto"              the new chats and New chat leave
FOLDER = 2.60                   # "oʻsha proyektning"   Claude's orange folder "Biologiya"
INTO = (2.80, 3.40)             # "proyektning ichiga"  the 1-chat slides into the folder
OPEN = 3.34                     # "kirasiz"             the flap opens
DIVE, DIVE_D = 3.44, 0.62       #                       the camera dives into the folder -> Projects
# "va boʻladigan sohangizmi, ishlaydigan qanaqadir proyekt ustida ishlayapsizmi,"
A_IN = 3.95                     # (the dive lands)      project A: Biologiya, the folder we dove into
A_CAP = 4.74                    # "sohangizmi"          its tag "Sohangiz"
B_IN = 5.62                     # "ishlaydigan"         project B: Ish proyekti
# "oʻshani toʻgʻridan-toʻgʻri oʻsha proyektning ichida ishlaysiz."
CUR_IN = 7.12
PICK = 7.78                     # "oʻshani"             the cursor clicks Biologiya: orange ring, B dims
CHATS = [9.04, 9.40, 9.68]      # "oʻsha proyektning ichida ishlaysiz"   + three new chats inside the project
CUR_OUT = 10.05
# "Hamma kontekstini bizning Claude'imiz ushlab qoladigani sababli,"
B_OUT = 10.40                   # "Hamma"
KBOX = 10.73                    # "kontekstini"         the Kontekst box
FLY0, FLY_STEP, FLY_D = 10.95, 0.09, 0.5        # the book, 4 files, 4 chats fly into it
CL = 11.83                      # "Claude'imiz"
HOLD = 12.43                    # "ushlab"              an orange frame draws round Claude + the box
HOLD_OK = 12.71                 # "qoladigani"          ✓
# ‖ cut 13.71 ‖ "proyekt haqida umumiy maʼlumotga ega boʻladi. Shuning uchun, bu proyekt…"
F_IN = 13.75
F_WORDS = [("Proyekt", 13.79), ("haqida", 14.07), ("umumiy", 14.45), ("maʼlumot", 14.75)]
F_OK = 15.17                    # "ega boʻladi"
F_OUT = 16.30                   # (before the end) the card leaves: 6cld opens on his plain face

MOVES = [(INTO[0], INTO[1], 12), (DIVE, DIVE + DIVE_D, 8), (B1[1] - TOUT, B1[1], 8), (B_OUT, B_OUT + 0.45, 4),
         (FLY0, FLY0 + 8 * FLY_STEP + FLY_D, 4)] + ([] if OPEN_HELD else [(B1[0], B1[0] + TIN, 8)])
ACTIVE_FROM = 0.0

SFX = [  # (time, kind, peak dB, pan)
    (STRIKE, "scratch", -32, 0.3), (STRIKE + 0.05, "thump", -29, 0.3), (FOLDER, "pop", -30, 0.3),
    (DIVE, "swish", -30, 0.0), (A_IN + 0.05, "pop", -31, -0.4), (A_CAP, "tick", -32, -0.4), (B_IN, "pop", -30, 0.4), (PICK, "click", -26, -0.3)] + [
    (t0, "click", -28, -0.2) for t0 in CHATS] + [
    (KBOX, "pop", -30, 0.4), (FLY0 + FLY_D - 0.05, "tick", -34, 0.3),
    (FLY0 + 5 * FLY_STEP + FLY_D - 0.05, "tick", -34, 0.4), (CL, "thump", -28, 0.4), (HOLD_OK, "ding", -29, 0.4),
    (B1[1] - TOUT, "swish", -31, 0.0), (F_IN, "swish", -33, 0.5), (F_OK, "ding", -29, 0.5)] + (
    [] if OPEN_HELD else [(B1[0] + 0.05, "swish", -30, 0.0)] + [(t0, "pop", -31, 0.2 + i * 0.2) for i, t0 in enumerate(Y_IN)])


# ---------------------------------------------------------------- small pieces
def page(c):
    c.drawRect(skia.Rect.MakeWH(W, H), paint(PAGE))


def put(c, t, t0, cx, cy, fn, dur=0.6, out=None, outdur=0.45, scale=1.0):
    """fn(c) draws centred on (0, 0); the soft entrance at t0, a soft exit at `out`"""
    if t < t0 or (out is not None and t >= out + outdur):
        return
    a, rise, s = enter(t, t0, dur)
    if out is not None and t > out:
        k = clamp((t - out) / outdur)
        a *= 1 - smooth(k)
        rise -= ease_in(k) * 40
    if a <= 0.002:
        return
    c.save()
    c.translate(cx, cy + rise)
    c.scale(s * scale, s * scale)
    if a < 0.999:
        c.saveLayerAlpha(None, int(255 * a))
    fn(c)
    if a < 0.999:
        c.restore()
    c.restore()


def dashed_rrect(c, x, y, w, h, r, rgb=MUTED, sw=6, a=1.0, on=30, off=22):
    p = stroke(rgb, sw, a)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], 0))
    c.drawRRect(rrect(x, y, w, h, r), p)


def dna(c, cx, cy, h, rgb=WHITE, a=1.0, sw=None):
    """a DNA helix in Lucide's line style (4cld draws its book cover the same way), tilted like 4cld's"""
    sw = sw or h * 0.075
    amp = h * 0.2
    c.save()
    c.translate(cx, cy)
    c.rotate(-35)
    ys = np.linspace(-h / 2, h / 2, 40)
    for ph in (0, math.pi):
        p = skia.Path()
        for i, yy in enumerate(ys):
            xx = amp * math.sin(yy / h * 2.2 * math.pi + ph)
            (p.moveTo if i == 0 else p.lineTo)(xx, yy)
        c.drawPath(p, stroke(rgb, sw, a))
    for k in range(-2, 3):
        yy = k * h * 0.19
        xx = amp * math.sin(yy / h * 2.2 * math.pi)
        if abs(xx) > amp * 0.25:
            c.drawLine(-abs(xx) * 0.8, yy, abs(xx) * 0.8, yy, stroke(rgb, sw * 0.8, a))
    c.restore()


def book(c, cx, cy, h, a=1.0, title="Biologiya", dashed=False):
    """the Biologiya textbook as 4cld draws it: an orange cover with a DNA helix and its title in serif"""
    if a <= 0.002:
        return
    w = h * 0.74
    x, y = cx - w / 2, cy - h / 2
    if dashed:
        dashed_rrect(c, x, y, w, h, h * 0.06, MUTED, max(3, h * 0.018), a, on=h * 0.07, off=h * 0.05)
        return
    c.drawRRect(rrect(x + w * 0.04, y + h * 0.05, w, h * 0.96, h * 0.05), paint((0, 0, 0), 0.16 * a,
                MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.04)))
    c.drawRRect(rrect(x + w * 0.05, y + h * 0.035, w * 0.98, h * 0.96, h * 0.05), paint(CREAM_2, a))
    c.drawRRect(rrect(x, y, w, h * 0.96, h * 0.05), paint(ACCENT, a))
    c.drawRRect(rrect(x, y, w * 0.13, h * 0.96, h * 0.05), paint(mix(ACCENT, (0, 0, 0), 0.16), a))
    cxx = x + w * 0.565
    dna(c, cxx, y + h * 0.33, h * 0.36, WHITE, a)
    if h >= 120:
        size = h * 0.13
        while tw(title, "serif", size) > w * 0.72 and size > 6:
            size *= 0.94
        ctext(c, title, cxx, y + h * 0.70, "serif", size, WHITE, a)
        c.drawLine(cxx - w * 0.2, y + h * 0.76, cxx + w * 0.2, y + h * 0.76, stroke(WHITE, max(2, h * 0.01), 0.7 * a))


def folder_parts(c, cx, cy, w, part, a=1.0, fill=ACCENT, open_=0.0):
    """kit.folder() split in two, so things can slide in between the back and the front flap"""
    if a <= 0.002:
        return
    h = w * 0.72
    x, y = cx - w / 2, cy - h / 2
    back = mix(fill, (0, 0, 0), 0.18)
    if part == "back":
        c.save()
        c.translate(0, h * 0.04)
        c.drawRRect(rrect(x, y + h * 0.12, w, h * 0.88, h * 0.07), paint((0, 0, 0), 0.16 * a,
                    MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.05)))
        c.restore()
        c.drawRRect(rrect(x, y, w * 0.42, h * 0.3, h * 0.06), paint(back, a))
        c.drawRRect(rrect(x, y + h * 0.12, w, h * 0.88, h * 0.07), paint(back, a))
        return
    c.save()
    c.translate(0, y + h)
    c.skew(-0.35 * open_, 0)
    c.scale(1, 1 - 0.18 * open_)
    c.translate(0, -(y + h))
    c.save()
    c.translate(0, h * 0.03)
    c.drawRRect(rrect(x, y + h * 0.26, w, h * 0.74, h * 0.07), paint((0, 0, 0), 0.16 * a,
                MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.04)))
    c.restore()
    c.drawRRect(rrect(x, y + h * 0.26, w, h * 0.74, h * 0.07), paint(fill, a))
    c.restore()


def new_chat_pill(c, cx, cy, s=1.0, a=1.0):
    """claude.ai's New chat (clusag2): the orange plus disc and the label"""
    w, h = 640 * s, 170 * s
    c.save()
    c.translate(cx, cy)
    soft_shadow(c, -w / 2, -h / 2, w, h, h / 2, a=0.16 * a, sigma=30 * s, dy=12 * s)
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), paint(WHITE, a))
    c.drawRRect(rrect(-w / 2, -h / 2, w, h, h / 2), stroke(HAIR, 4 * s, a))
    c.drawCircle(-w / 2 + 95 * s, 0, 52 * s, paint(ACCENT, a))
    c.drawLine(-w / 2 + 73 * s, 0, -w / 2 + 117 * s, 0, stroke(WHITE, 9 * s, a))
    c.drawLine(-w / 2 + 95 * s, -22 * s, -w / 2 + 95 * s, 22 * s, stroke(WHITE, 9 * s, a))
    text(c, "New chat", -w / 2 + 180 * s, 26 * s, "uisb", 74 * s, INK, a)
    c.restore()


# ---------------------------------------------------------------- 4cld's last page (stand-in, from its hand-over note)
H4_X, H4_Y, H4_W, H4_H = [200, 1080, 1960, 2840], 420, 800, 1400


def standin_held4(c):
    page(c)
    new_chat_pill(c, 1920, 200)
    for i, x in enumerate(H4_X):
        c.save()
        c.translate(x, H4_Y)
        card(c, H4_W, H4_H, fill=WHITE)
        if i == 0:
            c.drawRRect(rrect(0, 0, H4_W, H4_H, 54), stroke(ACCENT, 7))
            text(c, "1-chat", 60, 115, "uisb", 60, GREY)
            c.drawRRect(rrect(110, 190, 630, 520, 44), paint(CREAM_2))
            for j in range(3):
                c.save()
                c.translate(540 + j * 40, 450)
                c.rotate(-10 + j * 10)
                file_icon(c, 0, 0, 260, "PDF")
                c.restore()
            book(c, 290, 450, 330)
            draw_sprite(c, "claude", 110, 830, 84, shadow=False)
            for j, lw in enumerate([0.95, 0.8, 0.88, 0.5]):
                c.drawRRect(rrect(180, 800 + j * 80, 540 * lw, 40, 20), paint(SKEL))
        else:
            text(c, "Yangi chat", 60, 115, "uisb", 60, GREY)
            draw_sprite(c, "claude", 170, 330, 110, shadow=False)
            c.drawCircle(290, 250, 52, paint(MUTED))
            ctext(c, "?", 290, 276, "serif", 76, WHITE)
            for j, lw in enumerate([0.8, 0.55]):
                c.drawRRect(rrect(250, 315 + j * 70, 440 * lw, 40, 20), paint(SKEL))
            book(c, 260, 880, 360, dashed=True)
            dashed_rrect(c, 450, 880 - 175, 270, 350, 26, MUTED, 6)
        c.restore()


def held4_cmd():
    """4cld's last frame -> assets/held4.png, its pieces with their shadows as alpha -> assets/held4_N.png + held4.json"""
    out = np.zeros((H, W, 4), np.uint8)
    src = "stand-in (5cld render.py, from 4cld's hand-over note)"
    r4 = f"{WORK}/4cld/render.py"
    if os.path.exists(r4):
        spec = importlib.util.spec_from_file_location("render4cld", r4)
        m = importlib.util.module_from_spec(spec)
        cwd = os.getcwd()
        os.chdir(os.path.dirname(r4))
        try:
            spec.loader.exec_module(m)
            fi = m.NFRAMES - 1
            frame = np.zeros((H, W, 4), np.uint8)
            frame[..., 3] = 255
            m.render_frame(frame, fi / FPS, out)
            src = f"4cld render.py, frame {fi}"
        finally:
            os.chdir(cwd)
            kit.use(SP)
            kit._IMGS.clear()
    else:
        surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        standin_held4(surf.getCanvas())
    rgb = out[..., :3].astype(np.int16)
    Image.fromarray(out[..., :3]).save(f"{SP}/assets/held4.png")
    d = rgb - np.array(PAGE, np.int16)
    bright = d.min(axis=2) > 4
    sat = (rgb.max(axis=2) - rgb.min(axis=2)) > 30
    pieces = []
    # the cards: columns with plenty of bright (white) pixels below the top bar
    colcount = bright[380:].sum(axis=0)
    on = colcount > 300
    runs, x0 = [], None
    for x in range(W + 1):
        v = on[x] if x < W else False
        if v and x0 is None:
            x0 = x
        if not v and x0 is not None:
            if x - x0 > 300:
                runs.append((x0, x))
            x0 = None
    for (xa, xb) in runs:
        rows = bright[:, xa:xb].sum(axis=1) > 0.3 * (xb - xa)
        ys = np.where(rows[380:])[0] + 380
        pieces.append(["card", xa, int(ys.min()), xb - xa, int(ys.max() - ys.min() + 1)])
    # the top bar (New chat): anything bright above the cards
    ys, xs = np.where(bright[:380])
    if len(xs):
        pieces.append(["pill", int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)])
    meta = {"source": src, "pieces": []}
    card_top = min([p[2] for p in pieces if p[0] == "card"] + [H]) - 50
    for n, (kind, x, y, w, h) in enumerate(pieces):
        neigh = [p for p in pieces if p is not pieces[n] and p[0] == "card" and kind == "card"]
        gl = min([x - (q[1] + q[3]) for q in neigh if q[1] + q[3] <= x] + [200])
        gr = min([q[1] - (x + w) for q in neigh if q[1] >= x + w] + [200])
        ml, mr = int(min(110, gl / 2)), int(min(110, gr / 2))
        mt, mb = (50, 130) if kind == "card" else (60, 200)
        X0, Y0 = max(0, x - ml), max(0, y - mt)
        X1, Y1 = min(W, x + w + mr), min(H, y + h + mb)
        if kind == "pill":          # meet the cards' top margin, never overlap it
            Y1 = min(Y1, card_top)
        sub = rgb[Y0:Y1, X0:X1]
        yy, xx = np.mgrid[Y0:Y1, X0:X1]
        r = 60 if kind == "card" else h / 2
        ex = 8
        cxr = np.clip(xx, x - ex + r, x + w + ex - r)
        cyr = np.clip(yy, y - ex + r, y + h + ex - r)
        inside = (xx >= x - ex) & (xx < x + w + ex) & (yy >= y - ex) & (yy < y + h + ex) & (np.hypot(xx - cxr, yy - cyr) <= r)
        opaque = inside | bright[Y0:Y1, X0:X1] | sat[Y0:Y1, X0:X1]
        sh = np.clip(1 - sub.mean(axis=2) / np.mean(PAGE), 0, 1)
        rgba = np.zeros(sub.shape[:2] + (4,), np.uint8)
        rgba[..., :3] = np.where(opaque[..., None], sub, 0)
        rgba[..., 3] = np.where(opaque, 255, np.round(sh * 255)).astype(np.uint8)
        Image.fromarray(rgba).save(f"{SP}/assets/held4_{n}.png")
        meta["pieces"].append({"kind": kind, "rect": [x, y, w, h], "img": [X0, Y0, X1 - X0, Y1 - Y0]})
    json.dump(meta, open(f"{SP}/assets/held4.json", "w"), indent=1)
    # how well the pieces put back together match the frame
    test = np.zeros((H, W, 4), np.uint8)
    surf = skia.Surface(test, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    cc = surf.getCanvas()
    page(cc)
    for n, p in enumerate(meta["pieces"]):
        X0, Y0, w, h = p["img"]
        cc.drawImage(image(f"held4_{n}"), X0, Y0)
    diff = np.abs(test[..., :3].astype(int) - rgb).max(axis=2)
    print(src, [(p["kind"], p["rect"]) for p in meta["pieces"]], "recomposed max diff", int(diff.max()),
          "pixels > 3:", int((diff > 3).sum()))


_HELD = None


def held():
    global _HELD
    if _HELD is None:
        _HELD = json.load(open(f"{SP}/assets/held4.json"))["pieces"]
    return _HELD


def held_piece(c, n, a=1.0, dx=0.0, dy=0.0, s=1.0, pivot=None):
    """piece n of 4cld's last page, moved by (dx, dy) and scaled s about its card's centre (or `pivot`)"""
    if a <= 0.002:
        return
    p = held()[n]
    X0, Y0, w, h = p["img"]
    x, y, rw, rh = p["rect"]
    px, py = pivot or (x + rw / 2, y + rh / 2)
    c.save()
    c.translate(px + dx, py + dy)
    c.scale(s, s)
    c.translate(-px, -py)
    c.drawImageRect(image(f"held4_{n}"), skia.Rect.MakeXYWH(X0, Y0, w, h), SAMPLE, skia.Paint(AntiAlias=True, Alphaf=clamp(a)))
    c.restore()


# ---------------------------------------------------------------- B1a: the new chats struck; the project folder; dive in
FX, FY, FW = 1920, 1000, 1000           # the folder


def s_open(c, t, open_=None):
    page(c)
    ps = held()
    cards = [i for i, p in enumerate(ps) if p["kind"] == "card"]
    pill = [i for i, p in enumerate(ps) if p["kind"] == "pill"]
    first, rest = cards[0], cards[1:]
    # New chat and the three new chats: struck on "ochmaysiz", then away
    for j, n in enumerate(pill + rest):
        k = j - len(pill)
        a = 1.0
        rise = 0.0
        if not OPEN_HELD:
            a, rise, _ = enter(t, Y_IN[max(0, k)] - 0.04, 0.6)
        dim = 0.45 * smooth((t - STRIKE - 0.18 - max(k, 0) * 0.06) / 0.3) if k >= 0 else 0.0
        ko = clamp((t - Y_OUT - max(k, 0) * 0.05) / 0.45)
        a *= (1 - dim) * (1 - smooth(ko))
        held_piece(c, n, a, dy=rise - ease_in(ko) * 40)
        if k >= 0:
            sk = clamp((t - STRIKE - k * 0.06) / 0.22)
            if sk > 0:
                x, y, w, h = ps[n]["rect"]
                yy = y + h * 0.46 - ease_in(ko) * 40
                x0, x1 = x - 40, x + w + 40
                c.drawLine(x0, yy + 30, lerp(x0, x1, ease_out(sk)), yy + 30 - 60 * ease_out(sk), stroke(RED, 18, 1 - smooth(ko)))
    # Claude's orange folder, "Biologiya"; the 1-chat slides in between its back and its front flap
    op = ease_out((t - OPEN) / 0.3) if open_ is None else open_
    fa, frise, fs = enter(t, FOLDER, 0.6)
    if fa > 0:
        c.save()
        c.translate(FX, FY + frise)
        c.scale(fs, fs)
        c.translate(-FX, -FY)
        c.saveLayerAlpha(None, int(255 * fa))
        folder_parts(c, FX, FY, FW, "back")
        c.restore()
        c.restore()
    x, y, w, h = ps[first]["rect"]
    k = ease_in_out((t - INTO[0]) / (INTO[1] - INTO[0]))
    cx0, cy0 = x + w / 2, y + h / 2
    tx, ty = FX, FY - 60
    s = lerp(1.0, 0.40, k)
    held_piece(c, first, 1.0 if OPEN_HELD else enter(t, 0.5, 0.6)[0], dx=lerp(0, tx - cx0, k),
               dy=lerp(0, ty - cy0, k) - math.sin(math.pi * k) * 140, s=s)
    if fa > 0:
        c.save()
        c.translate(FX, FY + frise)
        c.scale(fs, fs)
        c.translate(-FX, -FY)
        c.saveLayerAlpha(None, int(255 * fa))
        folder_parts(c, FX, FY, FW, "front", open_=op)
        c.restore()
        c.restore()
    la, lr, _ = enter(t, FOLDER + 0.1, 0.6)
    ctext(c, "P R O Y E K T", FX, FY - 470 + lr, "uisb", 62, ACCENT, la)
    ctext(c, "Biologiya", FX, FY + 560 + lr, "serif", 150, INK, la)


# ---------------------------------------------------------------- B1b: claude.ai Projects, two projects; chats inside one
PA_X, PB_X, P_Y, P_W, P_H = 425, 2065, 400, 1500, 1620
ROW_Y0, ROW_DY, ROW_H = 900, 165, 145
PROJ = {
    "A": dict(x=PA_X, title="Biologiya", cap="Sohangiz", cap_t=A_CAP, icon="graduation-cap",
              files=[("book", None)] + [("PDF", None)] * 4, chats=4),
    "B": dict(x=PB_X, title="Ish proyekti", cap="Ishingiz", cap_t=B_IN + 0.25, icon="laptop",
              files=[("XLSX", None), ("DOCX", None), ("PDF", None)], chats=2),
}
FILE_X = [160, 380, 560, 740, 920]
KB_X, KB_Y, KB_W, KB_H = 2265, 900, 1100, 880   # the Kontekst box
KB_FILES = [(KB_X + 130 + j * 210, 1140) for j in range(5)]
KB_CHATS = [(KB_X + 172 + j * 252, 1420) for j in range(4)]
CL_XY, CL_S = (2815, 655), 300
FRAME = (2205, 460, 1220, 1380)


def n_chats_a(t):
    return 1 + sum(1 for t0 in CHATS if t >= t0)


def fly_k(t, i):
    return clamp((t - FLY0 - i * FLY_STEP) / FLY_D)


def num_disc(c, cx, cy, r, n, a=1.0):
    c.drawCircle(cx, cy, r, paint(INK, a))
    ctext(c, str(n), cx, cy + r * 0.42, "uisb", r * 1.2, WHITE, a)


def chat_chip(c, cx, cy, n, s=1.0, a=1.0):
    """a chat in the Kontekst box: its number disc and a chat bubble"""
    w, h = 225 * s, 120 * s
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, 32 * s), paint(WHITE, a))
    c.drawRRect(rrect(cx - w / 2, cy - h / 2, w, h, 32 * s), stroke(HAIR, 3, a))
    num_disc(c, cx - w / 2 + 62 * s, cy, 34 * s, n, a)
    icon(c, "message-circle", cx + 38 * s, cy, 64 * s, ACCENT, a, sw=2.0)


def project_card(c, t, key, ring=0.0, gone=None):
    """a claude.ai project as a card: folder + title + caption, its files, its chats (A gets new ones on CHATS)"""
    p = PROJ[key]
    w, h = P_W, P_H
    soft_shadow(c, 0, 0, w, h, 54)
    c.drawRRect(rrect(0, 0, w, h, 54), paint(WHITE))
    c.drawRRect(rrect(0, 0, w, h, 54), stroke(HAIR, 3))
    if ring > 0:
        pth = skia.Path()
        pth.addRRect(rrect(-14, -14, w + 28, h + 28, 66))
        draw_on(c, pth, stroke(ACCENT, 8), ring)
    folder(c, 155, 175, 170)
    icon(c, p["icon"], 155, 200, 70, WHITE, sw=2.2)
    text(c, p["title"], 285, 210, "serif", 120, INK)
    ca, cr, _ = enter(t, p["cap_t"] - 0.04, 0.5)      # its tag lands on its word ("sohangizmi" / "ishlaydigan")
    if ca > 0:
        cw = tw(p["cap"], "uisb", 54) + 54 * 2.65
        chip(c, 288 + cw / 2, 292 + cr * 0.6, p["cap"], 54, ACCENT, PEACH, p["icon"], ca, border=None, icon_rgb=ACCENT)
    c.drawLine(0, 365, w, 365, stroke(HAIR, 3))
    text(c, "Fayllar", 70, 455, "uisb", 56, GREY)
    for j, (ext, _) in enumerate(p["files"]):
        lit = 0.0
        if key == "A":
            k = fly_k(t, j)
            lit = math.exp(-max(0.0, (t - FLY0 - j * FLY_STEP)) / 0.35) if t >= FLY0 + j * FLY_STEP else 0.0
        if lit > 0.01:
            c.drawRRect(rrect(FILE_X[j] - 95, 495, 190, 210, 28), paint(PEACH, lit))
        if ext == "book":
            book(c, FILE_X[j], 600, 200)
        else:
            file_icon(c, FILE_X[j], 600, 180, ext)
    c.drawLine(0, 765, w, 765, stroke(HAIR, 3))
    text(c, "Chatlar", 70, 855, "uisb", 56, GREY)
    n = n_chats_a(t) if key == "A" else p["chats"]
    rtext(c, f"{n} ta chat", w - 190, 855, "uisb", 56, INK)
    plus_press = 1 - 0.15 * max([bump(t, t0 - 0.06, 1, 0.18) for t0 in CHATS]) if key == "A" else 1.0
    c.save()
    c.translate(w - 100, 836)
    c.scale(plus_press, plus_press)
    c.drawCircle(0, 0, 46, paint(ACCENT))
    c.drawLine(-19, 0, 19, 0, stroke(WHITE, 8))
    c.drawLine(0, -19, 0, 19, stroke(WHITE, 8))
    c.restore()
    for i in range(p["chats"]):
        if key == "A" and i >= 1:
            ra, rr, _ = enter(t, CHATS[i - 1] - 0.02, 0.45)
        else:
            ra, rr = 1.0, 0.0
        if ra <= 0:
            continue
        y = ROW_Y0 + i * ROW_DY + rr
        lit = 0.0
        if key == "A":
            fi = len(p["files"]) + i
            lit = math.exp(-max(0.0, (t - FLY0 - fi * FLY_STEP)) / 0.35) if t >= FLY0 + fi * FLY_STEP else 0.0
        c.drawRRect(rrect(50, y, w - 100, ROW_H, 36), paint(mix(CREAM, PEACH, lit), ra))
        num_disc(c, 125, y + ROW_H / 2, 40, i + 1, ra)      # 4cld's chats are numbered the same way
        if key == "A":
            text(c, "Biologiya" if i == 0 else "Yangi chat", 195, y + ROW_H / 2 + 24, "serif", 76, INK, ra)
        else:
            for j, lw in enumerate([420, 260]):
                c.drawRRect(rrect(195, y + 38 + j * 44, lw, 26, 13), paint(SKEL, ra))
        # each chat inside the project has the files already
        if key == "A":
            book(c, w - 290, y + ROW_H / 2, 96, ra)
            file_icon(c, w - 175, y + ROW_H / 2, 92, "PDF", ra)
        else:
            file_icon(c, w - 175, y + ROW_H / 2, 92, "XLSX", ra)


def cursor_xy(t):
    pts = [(CUR_IN, (3000, 2050)), (PICK - 0.08, (1350, 1180)), (PICK + 0.35, (1350, 1180)),
           (CHATS[0] - 0.12, (PA_X + P_W - 92, P_Y + 850)), (CUR_OUT, (PA_X + P_W - 92, P_Y + 850)), (CUR_OUT + 0.4, (PA_X + P_W + 60, P_Y + 1000))]
    for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
        if t < t1:
            k = ease_in_out((t - t0) / (t1 - t0))
            return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k)
    return pts[-1][1]


def s_projects(c, t):
    draw_page_base(c)
    ha, hr, _ = enter(t, DIVE + 0.15, 0.6)
    text(c, "Projects", PA_X, 290 + hr, "serif", 130, INK, ha)
    # project A, picked on "oʻshani"
    ring = ease_in_out((t - PICK) / 0.4)
    put(c, t, A_IN - 0.04, PA_X + P_W / 2, P_Y + P_H / 2,
        lambda cc: (cc.translate(-P_W / 2, -P_H / 2), project_card(cc, t, "A", ring)), 0.6)
    # project B: dims when A is picked, leaves on "Hamma"
    dim = 0.5 * smooth((t - PICK) / 0.35)

    def fb(cc):
        cc.translate(-P_W / 2, -P_H / 2)
        if dim > 0:
            cc.saveLayerAlpha(None, int(255 * (1 - dim)))
        project_card(cc, t, "B")
        if dim > 0:
            cc.restore()
    put(c, t, B_IN - 0.04, PB_X + P_W / 2, P_Y + P_H / 2, fb, 0.6, out=B_OUT, outdur=0.45)
    # the Kontekst box: the book, the files and the chats fly in
    ka, kr, ks = enter(t, KBOX - 0.04, 0.6)
    if ka > 0:
        c.save()
        c.translate(0, kr)
        c.saveLayerAlpha(None, int(255 * ka))
        soft_shadow(c, KB_X, KB_Y, KB_W, KB_H, 54)
        c.drawRRect(rrect(KB_X, KB_Y, KB_W, KB_H, 54), paint(CREAM))
        c.drawRRect(rrect(KB_X, KB_Y, KB_W, KB_H, 54), stroke(HAIR, 3))
        text(c, "Kontekst", KB_X + 70, KB_Y + 120, "uisb", 72, INK)
        for j, (sx, sy) in enumerate(KB_FILES):
            dashed_rrect(c, sx - 80, sy - 95, 160, 190, 26, HAIR, 4, 1 - smooth(fly_k(t, j) * 3 - 2))
        for j, (sx, sy) in enumerate(KB_CHATS):
            dashed_rrect(c, sx - 112, sy - 60, 225, 120, 32, HAIR, 4, 1 - smooth(fly_k(t, 5 + j) * 3 - 2))
        nf = sum(1 for j in range(5) if fly_k(t, j) >= 1)
        nc = sum(1 for j in range(4) if fly_k(t, 5 + j) >= 1)
        ok = smooth((t - HOLD_OK) / 0.3)
        ctext(c, f"{nf} ta fayl · {nc} ta chat", KB_X + KB_W / 2, KB_Y + KB_H - 95, "uisb", 66, mix(GREY, INK, (nf + nc) / 9))
        c.restore()
        c.restore()
    # the flying items (and where they've landed)
    srcs = [(PA_X + FILE_X[j], P_Y + 600) for j in range(5)] + [(PA_X + P_W - 230, P_Y + ROW_Y0 + i * ROW_DY + ROW_H / 2) for i in range(4)]
    dsts = KB_FILES + KB_CHATS
    for i, (p0, p1) in enumerate(zip(srcs, dsts)):
        k = fly_k(t, i)
        if k <= 0:
            continue
        e = ease_in_out(k)
        x, y = lerp(p0[0], p1[0], e), lerp(p0[1], p1[1], e) - math.sin(math.pi * e) * 220
        if i == 0:
            book(c, x, y, lerp(200, 170, e))
        elif i < 5:
            file_icon(c, x, y, lerp(180, 160, e), "PDF")
        else:
            chat_chip(c, x, y, i - 4, lerp(0.8, 1.0, e))
    # Claude lands on top; on "ushlab" an orange frame draws round both, ✓
    put(c, t, CL - 0.04, *CL_XY, lambda cc: draw_sprite(cc, "claude", 0, 0, CL_S), 0.6)
    fk = ease_in_out((t - HOLD) / 0.45)
    if fk > 0:
        pth = skia.Path()
        pth.addRRect(rrect(*FRAME, 70))
        draw_on(c, pth, stroke(ACCENT, 10), fk)
    badge(c, FRAME[0] + FRAME[2] - 10, FRAME[1] + 10, 74, t, HOLD_OK)
    # the cursor
    if CUR_IN <= t < CUR_OUT + 0.4:
        x, y = cursor_xy(t)
        a = smooth((t - CUR_IN) / 0.2) * (1 - smooth((t - CUR_OUT) / 0.4))
        press = 1 - 0.15 * max([bump(t, t0 - 0.06, 1, 0.18) for t0 in [PICK] + CHATS])
        draw_cursor(c, x, y, 8.6, a, press)


def b1_page(c, t):
    if t < DIVE:
        s_open(c, t)
        return
    k = ease_in_out((t - DIVE) / DIVE_D)
    if k >= 1:
        s_projects(c, t)
        return
    # the dive: Projects comes up from slightly behind while the folder page grows past the camera and fades
    c.save()
    s = lerp(1.06, 1.0, k)
    c.translate(W / 2, H / 2)
    c.scale(s, s)
    c.translate(-W / 2, -H / 2)
    s_projects(c, t)
    c.restore()
    a = 1 - smooth((k - 0.2) / 0.6)
    if a > 0.002:
        c.save()
        c.saveLayerAlpha(None, int(255 * a))
        z = lerp(1.0, 3.6, ease_in(k) * 0.6 + k * 0.4)
        c.translate(FX, FY)
        c.scale(z, z)
        c.translate(-FX, -FY)
        s_open(c, t)
        c.restore()
        c.restore()


# ---------------------------------------------------------------- F1: on his face, right of the head (held to the end)
F_X, F_Y, F_W, F_H = 2560, 400, 1160, 560


def f1_card(c, t):
    if t < F_IN:
        return

    def fn(cc):
        card(cc, F_W, F_H)
        draw_sprite(cc, "claude", 125, 130, 120, shadow=False)
        text(cc, "Claude", 215, 152, "uisb", 62, GREY)
        lines = [F_WORDS[:2], F_WORDS[2:]]
        for j, ln in enumerate(lines):
            x = 70
            for wd, t0 in ln:
                a, r, _ = enter(t, t0 - 0.04, 0.4)
                text(cc, wd, x, 335 + j * 155 + r * 0.6, "serif", 124, ACCENT if j == 1 else INK, a)
                x += tw(wd + " ", "serif", 124)
        badge(cc, F_W - 115, 125, 62, t, F_OK)
    shown(c, t, F_IN, F_OUT, F_X, F_Y, F_W, F_H, fn)


def face_overlays(c, t):
    f1_card(c, t)


# ---------------------------------------------------------------- frame
def footage_window(c, src, s, a, t):
    """his video (with whatever is on it) as a rounded window scaled s about the frame centre"""
    if a <= 0.002:
        return
    w, h = W * s, H * s
    x, y = (W - w) / 2, (H - h) / 2
    r = lerp(0, 90, clamp((1 - s) / 0.5))
    c.save()
    c.saveLayerAlpha(None, int(255 * a))
    soft_shadow(c, x, y, w, h, r, a=0.3, sigma=60, dy=30)
    c.clipRRect(rrect(x, y, w, h, r), True)
    c.translate(x, y)
    c.scale(s, s)
    c.drawImage(src, 0, 0, SAMPLE, skia.Paint(AntiAlias=True))
    face_overlays(c, t)
    c.restore()
    c.restore()


def scene(c, src, t):
    a, b = B1
    if a <= t < b:
        b1_page(c, t)
        if not OPEN_HELD and t < a + TIN:
            k = ease_in_out((t - a) / TIN)
            footage_window(c, src, lerp(1.0, 0.5, k), 1 - smooth((k - 0.35) / 0.65), t)
        elif t >= b - TOUT:
            k = ease_in_out((t - (b - TOUT)) / TOUT)
            footage_window(c, src, lerp(0.5, 1.0, k), smooth(k / 0.5), t)
        return
    c.drawImage(src, 0, 0)
    face_overlays(c, t)


def blur_samples(t):
    return max([n for a, b, n in MOVES if a <= t < b], default=1)


def render_frame(frame, t, out):
    """frame: H x W x 4 uint8 source; out: same-shape array written in place"""
    if t < ACTIVE_FROM:
        out[:] = frame
        return
    src = skia.Image.fromarray(frame, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType)
    surf = skia.Surface(out, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    n = blur_samples(t)
    if n == 1:
        scene(surf.getCanvas(), src, t)
        return
    acc = np.zeros((H, W, 4), np.float32)
    for k in range(n):
        scene(surf.getCanvas(), src, t + (k + 0.5) / n * SHUTTER / FPS)
        acc += out
    out[:] = (acc / n + 0.5).astype(np.uint8)


def decode_cmd(extra_in=(), extra_out=()):
    return [FFMPEG, "-v", "error", *extra_in, "-i", SRC, *extra_out, "-vf", "scale=in_color_matrix=bt709:in_range=tv,format=rgba",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-"]


def grab(t):
    fi = int(round(t * FPS))
    cmd = decode_cmd(("-ss", f"{fi / FPS:.5f}"), ("-frames:v", "1"))
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy(), fi


def still(t):
    frame, fi = grab(t)
    out = np.zeros((H, W, 4), np.uint8)
    render_frame(frame, fi / FPS, out)
    return Image.fromarray(out).convert("RGB")


def preview(times, name="sheet"):
    os.makedirs(f"{SP}/prev", exist_ok=True)
    tw_, th_ = 960, 540
    cols = 4
    rows = math.ceil(len(times) / cols)
    sheet = Image.new("RGB", (cols * tw_, rows * th_))
    for i, t in enumerate(times):
        im = still(t)
        im.save(f"{SP}/prev/s_{t:.2f}.jpg", quality=90)
        sheet.paste(im.resize((tw_, th_), Image.LANCZOS), (i % cols * tw_, i // cols * th_))
    sheet.save(f"{SP}/prev/{name}.jpg", quality=90)


def full(out_path, f0=0, f_end=NFRAMES):
    """frames f0..f_end-1 (so the render can run in chunks joined with the concat demuxer)"""
    dec = subprocess.Popen(decode_cmd(("-ss", f"{f0 / FPS:.5f}") if f0 else (), ("-frames:v", str(f_end - f0))),
                           stdout=subprocess.PIPE, bufsize=W * H * 4)
    enc = subprocess.Popen(
        [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", FPS_STR, "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-threads", "4",
         "-movflags", "+faststart", out_path], stdin=subprocess.PIPE)
    out = np.zeros((H, W, 4), np.uint8)
    i = f0
    while i < f_end:
        raw = dec.stdout.read(W * H * 4)
        if len(raw) < W * H * 4:
            break
        frame = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
        render_frame(frame, i / FPS, out)
        enc.stdin.write(out.tobytes())
        if i % 60 == 0:
            print(f"  frame {i}/{f_end}", flush=True)
        i += 1
    enc.stdin.close()
    enc.wait()
    print("frames", i - f0, "->", out_path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "held4":
        held4_cmd()
    elif cmd == "preview":
        preview([float(x) for x in sys.argv[2:]])
    elif cmd == "sheet":
        preview([float(x) for x in sys.argv[3:]], sys.argv[2])
    elif cmd == "still":
        os.makedirs(f"{SP}/prev", exist_ok=True)
        still(float(sys.argv[2])).save(f"{SP}/prev/still_{sys.argv[2]}.jpg", quality=92)
    elif cmd == "full":
        full(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0, int(sys.argv[4]) if len(sys.argv) > 4 else NFRAMES)
