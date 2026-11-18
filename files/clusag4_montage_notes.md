# clusag4: "Claude limit, 8 lifehacks", part 4 of 5: lifehack 7, the right model (2026-11-03)

**Brief:** after part 1's feedback ("the B-roll has to be B-roll … the number has to get big, and then there's the text, and then some kind of animation", for "all the lifehack ideas", and more of the coins-and-counter vibe), the user put this session on part 4 (sessions "2" and "3" took parts 2 and 3). Built straight from that brief; no separate scenario approval.

**Files:** source `sources/claude-usage/clusag4.mp4` (cut from `clusag.mp4` 7:31.22–10:12.88; 3840×2160, 29.97 fps, 4845 frames, 161.66 s). Pipeline in `_work/clusag4/`: `render.py` on `kit.py` (part 1's shared drawing code extracted unchanged: palette, cards, limit card, navigator tiles, claude.ai thread and page, cursor, `draw_chapter_page`), `sfx.py`, `make_text.py` → `text.json`, `align_mms.py` → `transcript.txt`. Renders in `output/clusag/`: `clusag4_montage.mp4`, `clusag4_montage_no-sfx.mp4`.

**Transcript:** the whole-video whisper (`_work/clusag/whisper.json`), corrected by hand, then MMS. "Opus besh besh" is shown as "Opus 5.5" (he says it twice, 60.95 and 156.68). He says "bizda uch xil model bor" (89.25) after naming four; the chips show the four without a number. "Extraga" (145.12) is shown as the effort "Extra". "bepul tekin" = the free plan ("Bepul").

**Source quirks:** jump cuts at 2.24, 33.10, 45.51, 65.13, 86.05, 88.29, 90.52, 120.19, 159.16. Head + sway x ≈ 1340–2380 (the 20 s shot leans left); the face cards stay in the right zone (x ≥ 2540).

## Timeline

About 136 s of the 161.7 are B-roll (84 %).

| Time | Word | What happens |
|---|---|---|
| 0.00–12.85 | "Yettinchi lifehack, toʻgʻri modelni tanlash … oddiy ishlarni ham Opus yoki Fable … koʻp tokenini sarflashiga … toʻgʻri kelib qoladi" | **chapter page** (window-in from frame 0): tiles 1–6 ✓, 7 orange; "7" lands big, glides left on "lifehack"; title; a task card "Oddiy ish / rangini oʻzgartirish" on "oddiy ishlarni"; Opus and Fable chips on their names; an arrow on "qoʻyib"; on "koʻp tokenini sarflashiga" 14 coins pour from the two chips across into a counter under the task (0 → 48 000 token), which turns red on "toʻgʻri kelib qoladi" |
| 13.00–25.3 | "qaysi modelni qanaqa effort … bilmaydi … jadval orqali … qaysi modelni qaysi kuchi … qanday sharoitlarda" | right: Claude card with two dropdowns, "Model" and "Effort", each with a wobbling orange "?"; on "jadval" it grows into an empty table: the dropdowns dock as the Model and Effort headers, "Vazifa" joins, three dashed rows fill as skeletons; each header lights on its words |
| 25.45–42.10 | TK1: "bepul … ikkita model … Haiku … Sonnet … arzon … tez … aqlliroq … sekinroq" | **the models table**: "Claude modellari", rows Plan / Tezlik / Aql / Narx, four column slots (Opus and Fable locked); the green "Bepul" band; Haiku and Sonnet headers on their names (peach wash on the one he's on); Haiku: 1 coin on "arzon", speed 5/5 on "tez", brains 2/5; Sonnet: brains 3/5 on "aqlliroq", speed 4/5 + 2 coins on "sekinroq" |
| 42.30–47.9 | "Haikudan koʻra ancha aqlliroq … Sonnetdan koʻproq foydalanishingiz kerak" | right: Haiku chip (struck and dimmed on "aqlliroq") over a big Sonnet chip; a "★ TAVSIYA" stamp on "koʻproq" |
| 47.95–88.80 | TK2: "$20 … Opus … Opus 5.5 … top … aqlliroq … sekin … Max yoki Ultra … Fable … eng kuchli … zoʻr … qimmat … sekin" | the same table: the "$20 / oy" band, the lock opens, Opus fills; "Opus 5.5" on "besh besh"; a black "♛ Top" pill on "top"; brains 4/5, 3 coins, speed 2/5; "Max · Ultra" unlocks Fable; brains 5/5 on "eng kuchli" and a "+" past the end on "zoʻr"; 5 coins on "qimmat"; speed 1/5 on "sekin" |
| 88.80–92.45 | "bizda uch xil model bor … effort ham bor" | low centre: Haiku · Sonnet · Opus · Fable chips; on "effort" they lift and an "Effort" pill (five bars) comes under them |
| 92.45–120.19 | TK3: "Effort degani … kuchi … besh xil … Low … Sonnet … harakat qilmasdan … bajaradi. Opus … High yoki Max … koʻp vaqtini sarflab … koʻp oʻylaydi" | **the effort page**: "Effort = kuch"; a slider with Low · Medium · High · Extra · Max; the knob on Low; Sonnet top right; Claude's thinking block: "Thinking… 1s", one line, "Thought for 2s", 2 coins into the counter (320 token), ✓ on "bajaradi"; Opus 5.5 replaces Sonnet; the knob to High, then Max; the block grows line by line while its timer runs to 48 s and coins stream into the counter (→ 18 400 token); "Thought for 48s" on "koʻp oʻylaydi" |
| 120.19–161.66 | TK3 cont.: the jadval | on the cut the effort page slides off and fades; the table "Vazifa · Model · Effort · Token": **Oddiy** (dokument, rang, shakl on their words) → Sonnet → High, "★ TAVSIYA" on "maslahat", 1 coin "kam", "tez" with a bolt; **Qiyin** (plan, arxitektura) → Fable / Opus → Extra / High, ✓ on "zoʻr tushadi", 4 coins "koʻp"; **Oʻrtacha** → Opus 5.5 → Medium, "90 % tasklar" with an orange ring around the row on "toʻqson foiz", ✓ on "bajara oladi". Ends on the page (part 5 opens on lifehack 8's chapter) |

## Placeholders and my wording (not his)

"Oddiy ish / rangini oʻzgartirish" (his "rangini" comes later), "48 000 token", "Claude modellari", the meter values (speed and brains out of 5; price as 1/2/3/5 coins: his words are "arzon", "aqlliroq", "sekinroq", "zoʻr", "qimmat", "sekin"), "Top" (his "top modellardan"), "Thinking…" / "Thought for 2s / 48s" (claude.ai's own English), the token counts 320 and 18 400, "kam" / "koʻp" / "tez" in the token column, "tasklar", "★ TAVSIYA".

## Sound

118 sounds (`render.SFX`, 4clvid's synths), the loudest −28 dB: a thump on the "7", swish on window moves and the page slide, a pop per arriving chip or card, ticks on meters, coins (one per coin in a burst), the bubbles and each slider stop, clicks on the slider knob and the unlocking plans, thump on the red counter and on each ★ TAVSIYA, a ding per ✓, "Top" and "Thought for 48s". Voice untouched.

## Checks

- Both files: 4845 frames (decoded count), 3840×2160, 29.97 fps, 161.66 s like the source, AAC 48 kHz stereo, tagged bt709 (`h264_metadata`). Voice peak −1.4 dB alone, −1.2 dB with the sounds. Muxed without `-shortest`.
- Untouched frames against the source (Y, frame i to frame i; frames 387 and 761): mean difference 2.06 / 1.97 against 12.15 / 3.18 for the next frame.
- Rendered by the shared queue (`_work/render_queue.py`, 4 chunks of 1212 frames, 01:35–01:54) after the first parallel render died when four sessions ran the PC out of memory at 23:43. The seams at 40.44, 80.88 and 121.32 s look continuous on the final file (`prev/final_sheet.jpg`). Checked on stills and contact sheets, not watched in real time.
