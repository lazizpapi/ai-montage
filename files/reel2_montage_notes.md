# Reel 2 (`sources/REELS/2.mp4`): montage notes

"Claude Code is free now: the **OmniRoute** plugin plugs it into 200+ models and gives 1.5 billion free tokens a month. When Claude's limit runs out it moves you to the next best model, so the session never stops. It also compresses your prompts. Comment *plyus*." This is the second reel in the REELS style. It was built on reel1's engine (`_work/reel1/`) with a new timeline and new cards.

## Output

| File | Contents |
|---|---|
| `output/REELS/reel2_montage.mp4` | voice + 33 synthesized sounds (v3) |
| `output/REELS/reel2_montage_no-sfx.mp4` | voice only |

- **Specs:** 1080×1920, 29.97 fps (30000/1001), 36.30 s (1088 frames), H.264 CRF 16 bt709, AAC 256k.
- **No music:** the user adds it.

## Brief and decisions (2026-10-27)

- "Montage the second reel… first make better ideas, then tell me what you need": the idea list was approved as is ("ok").
- **"Omni-rot" = OmniRoute** (github.com/diegosouzapw/OmniRoute: "Never stop coding", the free AI gateway, MIT, ★ 81.8k). Its README's "~1.6 B free tokens / month" matches his "bir yarim milliard". The transcript was corrected to "OmniRoute".
- **Accent = OmniRoute's coral `#E54D5E`** (its logo gradient runs to `#C93D4E`), per the reels rule that the accent takes the product's colour. Product cards borrow its **dark dashboard**: bg `#121417`, rows `#1F2227`, coral toggles, green "● Ulandi" dots. The logo is drawn as vectors from its `public/favicon.svg`, so its spokes can grow.
- **"200+" on screen**, matching his words (the repo now says 1,400+; the user chose 200).
- **CTA keyword = “+”** (the user's pick): a bare yellow "+" with glow. The quotes were dropped because they read as clutter around a single symbol.
- **Extras approved:**
  - the laptop Claude critter, with a speech bubble that goes $0 → ? → + (built in v1, removed at the user's request in v2/v3)
  - an Instagram DM banner from him with the OmniRoute link (comment → DM payoff). It uses his name + avatar from the Telegram screenshot, with no @handle.
- **New logos from the user:** `logos/qwen.png`, `logos/ollama.png` (opaque on white), set on cl1's white squircle (`ic_qwen.png`, `ic_ollama.png`).

## Feedback round 1 (2026-10-27) → v2 (rejected)

v2 read "text a bit below, like the chest" + "the good words bigger and tough" as:
- chest captions
- ExtraBold slamming key words with a thick dark outline
- a bottom DM banner, no mascot

The user's answer: "you get it the wrong way… the font before was very, very good… some kind of shadows behind some words, some kind of shit AI". v2 is kept as `render_v2.py`; don't repeat it.

## Feedback round 2 (2026-10-27) → v3 (current)

| # | The user said | Change in v3 (built on `render_v1.py`) |
|---|---|---|
| 1 | "the fonts and everything were good" | v1's caption style is back: Inter Display Bold + DM Serif italic accent words, the plain fade, no outline |
| 2 | "the first 2–3 seconds, the face is just speaking and you're putting text; it should be structured like the guideline sources: head, chin, chest" | The hook is now **the reference split** (the user picked A over B, a cleaner full-video hook, from stills `prev/hook_A.jpg` / `hook_B.jpg`): "Claude Code endi / [*tekin*]" in ink on the plate (baseline 300, box 322–452), the bill card at y 480–950, caption 1045, him in the window. **Hard cut at 2.73** to his full face for "Ha, toʻgʻri eshitdingiz, TEKINGA". Face shots keep one caption just under the chin (y 1000 ≈ 0.2 face-heights below his chin at ≈ 900, the reference's proportion) |
| 3 | "the message at the end is very low… it's going to be cropped… it should be shorter and a bit higher… on top, a bit lower from the top" | The DM banner is back **on top** but lowered out of Instagram's top bar: **y 196–336, 840 wide** (was 1008 full width at y 56 in v1, and at the bottom in v2). It drops from above |
| 4 | "the Claude pop at the top should be a bit lower" | The hook title moved from baseline 178 (over his video) to 300 on the plate |
| 5 | (v2 request kept) remove the mascot | No critter, no bubble, no landing pop |

`render.py` still has `HOOK=B python render.py …` for the full-video hook.

## What he says

Word times come from Gemini (`gemini-3.1-pro-preview`) + MMS_FA (`_work/reel2/transcript.txt`), 102 words. Speech runs 0.10–36.21 s; the last frame is a clean hold.

## Timeline (constants at the top of `_work/reel2/render.py`; cuts land 2 frames before the clause)

| Time | Layout | Beat |
|---|---|---|
| 0.00–2.73 | **split** (hook, v3) | "Claude Code endi / [*tekin*]" (ink + coral box) on the plate. The Claude billing card (claude.ai cream) sits under it: Pro $20 / Max 5x $100 / Max 20x $200. Every price rolls to $0 on "tekinga" (1.30, staggered 0.07) and the old price is struck. "Siz toʻlaysiz **$0** / oy" lands on "ishlatsangiz" (1.70) with a ka-ching. Caption at 1045; he is in the window with his head popping out |
| 2.73–4.50 | **full** | Hard cut to his face: "Ha, toʻgʻri / eshitdingiz" under the chin, then "**TEKINGA**" slams in yellow (×1.3 → 1) on 3.84 with a 0.3 s frame shake (scaled 2.2 %) |
| 4.50–7.17 | white | "Plagin / [*OmniRoute*]" (the box grows on the word, 5.36) + the GitHub repo card. The ★ Star counter rolls to 81.8k on "kerak boʻladi", with a ring |
| 7.17–12.88 | take | The repo card glides up, then **pushes** (8.02) to the **hub map**: the Claude Code node (8.40) → a link → the OmniRoute hub, whose spokes grow (8.70). The "N ta model" counter rolls to **200+** (9.26–9.98). 8 model icons pop on "eng zoʻr … modellariga" (Gemini, ChatGPT, DeepSeek, Qwen, Grok, Kimi, Ollama, Perplexity). On "ulab" (12.04) spokes draw to every icon and pulses run along them; "✓ Ulandi" |
| 12.88–15.68 | split | Free tiers card: "har oy" chip. A real **odometer** (a place only turns while the places below it wrap) rolls to **1 500 000 000** and turns coral with a glow at 14.50. "BEPUL" on "bepul"; provider quota bars fill on "token" |
| 15.68–17.98 | split | **Push** to the Claude Code terminal: code streams, the usage bar climbs, and at 100 % on "tugab" (17.34) it goes red, "✗ Claude usage limit reached · resets 5pm" opens, and the stream freezes |
| 17.98–23.12 | take | OmniRoute **Combo** card: "⚡ Auto-fallback" on "avtomatik". The Claude row turns red "Limit 100 %" and its toggle flips off on "Claudeni". The coral route rail slides to row 2 on "boshqa keyingi"; Gemini glows on "eng zoʻr"; its toggle flips on with "● Ulandi" on "ulab"; "✓ Gemini 3.1 Pro ulandi" |
| 23.12–25.86 | split | **The same terminal** carries on: the red box folds, "● Switched to gemini-3.1-pro · OmniRoute", and new lines scroll in on "sessiyani". The session bar runs orange → blue with no gap; a ⏸ on the seam is struck red; "✓ Toʻxtovsiz davom etadi" |
| 25.86–27.53 | **full** | "Eng" (serif) over "**qizigʻi**" (yellow slam), gone before "esa"; then normal captions |
| 27.53–31.10 | take | Prompt card: a chatty Uzbek prompt. Filler words are struck red one by one on "qisqartirib" (28.25), then collapse while the kept words glide into their new places (28.74–29.14; "tuzatmoqchiman," → "tuzat:"). Tokens roll 248 → 62, "−75 % token" on "tejashga", and the "siqish: RTK + Caveman" chip |
| 31.10–32.83 | **full** | Question captions under the chin ("bepul" accented). (v1 had the critter here; removed in v2/v3) |
| 32.83–36.30 | **full** (CTA) | "kommentga" (serif italic) + a big yellow **+** on "plyus", under the chin. The DM banner drops in on top (y 196–336, 840 wide) on "men sizga" (34.10) and the link is swept on "linkini" |

Time per layout (v3): split 30 %, take 39 %, full 24 %, white 7 %.

## Layout (px, 1080×1920)

These are reel1's, unchanged:
- split window x 78–1002, top 1300, footage 1:1
- split card x 117–963 from y 240
- caption centre 1045 (split) / 1000 (full) / card bottom + 96 (take)
- takeover cards centred on y 900, 900 wide

`head.json` matches reel1 (hair top 355–403, head cx 470–634).

The new parts:
- **Hook (split, v3):** title baseline 300, box 322–452; bill card x 117–963, y 480–950; caption 1045.
- **Face shots:** caption 1000 (his chin ≈ 900, hair top ≈ 355–403, eyes ≈ 660, mic ≈ 1110); TEKINGA baseline 1100; "Eng / qizigʻi" 1016 / 1146; "kommentga / +" 1043 / 1290.
- **DM banner (v3):** x 120–960, y 196–336.
- **Card heights** (base units, 846 wide):

  | Card | Height |
  |---|---|
  | bill | 470 |
  | repo | 440 |
  | hub | 920 |
  | free | 640 |
  | term | 640 |
  | combo | 800 |
  | prompt | 640 |

## Sounds (`sfx.py`, times from `render.SFX`)

34 sounds (a first pass had 42; trimmed to reel1's count). New synths:

| Sound | Recipe | Used on |
|---|---|---|
| `ticks` | accelerating/decelerating ticks | counters and price rolls |
| `kaching` | strike + 2093/3136 Hz bells | $0 |
| `thump` | 90 → 50 Hz knock, 0.14 s | TEKINGA |
| `error` | two falling square blips | limit |
| `notify` | 1568 → 2093 Hz | DM |

The rest are reel1's: whoosh on every cut and push, pop, ding, click, clunk, sweep, typing.

## Easy to change

- **Beats:** the constants at the top of `render.py`.
- **Words on the cards:** `PLANS`, `ICONS`, `PROVIDERS`, `STREAM` / `STREAM2`, `COMBO`, `PWORDS` (a `None` second field = dropped, a string = what the word becomes).
- **Captions:** `PHRASE_PLAN`.
- **Accent:** `ACCENT` / `ACCENT_2` / `ACCENT_DK`.

## Lessons

- **Odometer:** let every place turn continuously with the value and the top digit sits half-rolled at rest (1.5 B showed "1/2"). Only turn a place in the last ~14 % of its lower places' cycle.
- **Text reflow on deletion:** lay the text out twice (all words / kept words) and lerp each kept word between its two positions. Dropped words fade where they were, so the wrap never jumps.
- **A special as a sentence's first phrase** (TEKINGA, "Eng qizigʻi") still works as a caption barrier. Hide the special before the next spoken word so the normal captions can take over.

## How the job went (process lessons)

- **Ideas first worked.** The user asked for "better ideas first, then what you need, then montage". A beat-by-beat table (layout + what moves on which word), the asset list and 6 short questions got a one-word "ok". They answered the open questions (colour, keyword, number) briefly, so offer a default for each.
- **Research the product before designing.** A garbled name ("Omni-rot") resolved by web search gave the real product, its colour, logo SVG, dashboard screenshot and the claims to match ("1.5 B tokens/month"). That made the cards look like the product.
- **Ambiguous dictated feedback: show stills, don't guess.** "Text a bit below, like the chest… good words bigger and tough" was really about *layout structure*, not fonts. Guessing cost a full render (v2) and annoyed the user. When feedback can mean two things, render 2 options as stills and ask (AskUserQuestion with ASCII previews + still paths). That settled the hook in one answer.
- **"Like the guideline sources" means the reference's proportions.** Measure the reference relative to the face (its caption sits ≈ 0.2 face-heights under the chin) and scale to his face, rather than picking y values by eye.
- **Instagram crops and covers the edges.** The top ~190 px (Reels header) and the bottom (caption, username, buttons) are unsafe. Banners go on top below that bar and narrower than the frame, never at the bottom.
- **Keep every version runnable** (`render_v1.py`, `render_v2.py`), so a rejected change can be undone by copying a file, not by re-editing.
