"""builds render.py = part_head.py + reel1's shared kit (line ranges of _work/reel1/render.py) + part_body.py + io"""
import os
SP = os.path.dirname(os.path.abspath(__file__))
R1 = open(os.path.join(SP, "../reel1/render.py")).read().split("\n")


def lines(a, b):
    return "\n".join(R1[a - 1:b]) + "\n"


kit = (lines(205, 358) + lines(360, 372) + "\n\n" + lines(391, 425) + lines(427, 613) + "\n\n" + lines(660, 713)
       + "\n\n" + lines(1279, 1309) + "\n\n" + lines(1311, 1361) + "\n\n" + lines(1363, 1389) + "\n\n"
       + lines(1395, 1411) + "\n\n" + lines(1453, 1469) + "\n\n" + lines(1503, 1505))
kit = kit.replace('"serif": "DMSerifDisplay-Italic"}',
                  '"serif": "DMSerifDisplay-Italic", "serifD": "SourceSerif4-Display", "serifT": "SourceSerif4-Text"}')
kit = kit.replace("def card_frame(c, bw, bh, t, dark=False, accent=ACCENT, a=1.0, title=None, chrome=True, fill=None):",
                  "def card_frame(c, bw, bh, t, dark=False, accent=ACCENT, a=1.0, title=None, chrome=True, fill=None,\n"
                  "               beam_rate=1.0):")
kit = kit.replace("        top = (22, 22, 26) if dark else (246, 247, 249)",
                  "        top = (30, 29, 27) if dark else tuple(v * 0.972 for v in (fill or WHITE))")
kit = kit.replace("    beam(c, bw, bh, r, t, BEAM if accent == ACCENT else lerp_rgb(accent, WHITE, 0.55), a)",
                  "    beam(c, bw, bh, r, t * beam_rate, BEAM if accent == ACCENT else lerp_rgb(accent, WHITE, 0.55), a)")
kit = kit.replace("(44, 44, 50) if dark else (226, 229, 233)", "(52, 50, 47) if dark else HAIR")
for must in ("beam_rate", "serifD", "fill or WHITE", "else HAIR"):
    assert must in kit, must
io = lines(1697, 1797)
src = open(os.path.join(SP, "part_head.py")).read() + kit + open(os.path.join(SP, "part_body.py")).read() + "\n\n" + io
open(os.path.join(SP, "render.py"), "w").write(src)
print("render.py", src.count("\n"), "lines")
