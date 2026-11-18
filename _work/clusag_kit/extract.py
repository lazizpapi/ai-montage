# Build clusag_kit/kit.py from part 1's renderer: the helpers and the recurring objects, without part 1's timeline.
import ast, sys
src = open("clusag1/render.py", encoding="utf-8").read()
tree = ast.parse(src)
lines = src.splitlines(keepends=True)
FUNCS = """clamp lerp smooth ease_in_out ease_out ease_out_quart ease_in ease_out_back bump keys col mix paint stroke rrect soft_shadow
font tw text ctext rtext fmt image draw_sprite icon draw_on tick badge enter shown card card_head coin pill counter_pill bite_table draw_limit
nav_tile Msg msg_h thread_layout draw_msg draw_thread mini_thread_card draw_rail draw_page_base send_button composer typed_at draw_cursor copy_icon""".split()
CONSTS = """W H FPS_STR FPS SHUTTER PAGE CREAM CREAM_2 WHITE INK GREY MUTED HAIR ACCENT PEACH RED GREEN BAR_GREY SKEL TINTS RGT_X RGT_W LFT_X LFT_W
RAIL_W CX COL_X COL_W LIM_W LIM_H _RNG CRUMBS NAV_T NAV_G NAV_ROW NAV_DOCK_XY NAV_DOCK_S MSG_GAP SAMPLE CUR_PTS CUR_PATH""".split()
out = []
for node in tree.body:
    seg = "".join(lines[node.lineno - 1:node.end_lineno])
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in FUNCS:
        out.append(seg + "\n\n")
    elif isinstance(node, ast.Assign):
        names = [t.id for t in node.targets if isinstance(t, ast.Name)] + [e.id for t in node.targets if isinstance(t, ast.Tuple) for e in t.elts]
        if names and all(n in CONSTS or n.startswith("_") for n in names) and "TF" not in names:
            out.append(seg + "\n")
    elif isinstance(node, ast.For) and "CUR_PATH" in seg:
        out.append(seg + "\n")
head = '''"""The clusag kit: Claude's own paper, ink and orange; the claude.ai page, threads, composer, cursor; the recurring objects
(limit card, token counter, 8-lifehack navigator). Extracted from _work/clusag1/render.py by extract.py, then grown for clusag2+.
Each part's render.py does `from kit import *` after putting this folder on sys.path, and sets kit.SP to its own folder
(fonts/ and assets/ are read from there)."""
import math
import os

import numpy as np
import skia
from PIL import Image

SP = os.path.dirname(os.path.abspath(__file__))
_FONTS, _IMGS, _SVG = {}, {}, {}
TF = {}


def use(folder):
    """read fonts/ assets/ src/lucide/ from this part's folder"""
    global SP
    SP = folder
    TF.clear()
    TF.update({k: skia.Typeface.MakeFromFile(f"{SP}/fonts/{v}.ttf") for k, v in {
        "ui": "Inter-Regular", "uisb": "Inter-SemiBold", "bold": "InterDisplay-Bold", "xb": "InterDisplay-ExtraBold",
        "serif": "SourceSerif4-Display", "rb": "Roboto-Regular", "rbm": "Roboto-Medium"}.items()})


'''
open("clusag_kit/kit_base.py", "w", encoding="utf-8").write(head + "".join(out))
print(len(out), "blocks")
