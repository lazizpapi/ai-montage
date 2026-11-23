# 8cld: motion scenario (the clusag look, as 1cld)

## Source

`sources/Claude-Course/8cld.mp4`: 3840×2160, 29.97 fps, h264, **812 frames, 27.09 s**, voice peak −1.4 dB. Same blue room as 1cld (orange monitor + plant left, white lamp right, black laptop low centre). For 0–4 s he is looking down at the laptop, reading the price off it. **No jump cuts**: the highest scdet score is 0.44 (1cld's real cuts scored 1.75+); those peaks are hand moves. So face returns are plain window-outs with no cut under them, which works because the window shows his live video. Head + sway x ≈ 1600–2550, top y ≈ 280, chin ≈ 1100; his hands sweep wide at 10, 16 and 18 s.

## What he says (whisper large-v3 ×2 + per-span passes, corrected by hand, MMS-aligned)

| Time | Words |
|---|---|
| 0.12–5.82 | "Bu 20 dollar turadi, hozir mana bu yerda 17 dollar koʻrsatib turibdi, lekin oylik turadi, siz 20 dollar sizdan yechib oladi." |
| 6.16–7.72 | "Va bundan siz nima olasiz, shu mumkin." |
| 8.10–12.77 | "Bu yerda siz Fable modelini haftalik, yuzichini, bir martalik, uch martalik ishlatib koʻrsangiz boʻladi," |
| 13.29–23.11 | "va uning ichida har qanaqa, boya aytib oʻtganimdek, Claude Code, Connector, va Claude'ning 90 foizi, 99 foizi tarzi funksiyalarini, mana shu Pro planni olish orqali ochsangiz boʻladi." |
| 23.45–27.05 | "Pro planni, Pro planni ochganingizdan soʻng, sizga Claude limit beradi." |

**Continuity:** "Bu 20 dollar turadi" opens on *"this"*, so the clip clearly continues 7cld: the Pro plan was introduced there. I don't know what 7cld shows at its end. By default I open from his face into my own Pro card. If 7cld ends held on a plans page, 8cld should open straight on that page, with my Pro card matched to its look. The clip ends on "sizga Claude limit beradi", which 9cld presumably explains.

## The look

clusag / 1cld as they are: claude.ai's cream page, white and cream cards, ink, Claude orange as the only accent, green ✓; Source Serif 4 + Inter; the soft entrance; his video shrinking into a rounded window (0.78 s) and opening back out of one (0.55 s); `push_scenes` between scenes. Assets are only ones we already have: Claude's tile, Notion + Calendly (clusag3), the Lucide GitHub icon, the clusag fonts. **≈ 83 % B-roll** (22.6 of 27.1 s), two short face stretches.

## Timeline

| Time | His words | On screen |
|---|---|---|
| **B1** 0.00–6.15 | "Bu 20 dollar turadi…" | **The Pro plan card** (claude.ai's plan card, rebuilt). His video shrinks into a window from frame 0. In the middle of the page is a white card with Claude's tile, a serif **"Pro"** and an "Oylik · Yillik" toggle |
| 0.28 | "20 dollar turadi" | a serif **$20** lands with "/ oy" |
| 1.50–2.82 | "mana bu yerda **17** dollar koʻrsatib turibdi" | the cursor glides in. On "17" the toggle slides to **Yillik** and the price rolls 20 → **17**, with a small grey "yillik toʻlovda" under it. On "koʻrsatib" an orange underline draws under $17 |
| 3.62–4.58 | "lekin **oylik** … **20** dollar" | the toggle slides back to **Oylik**, the price rolls 17 → **20**, and the grey line becomes "har oy" |
| 4.92–5.56 | "sizdan **yechib oladi**" | three month chips drop out of the card in a wave: "1-oy −$20 · 2-oy −$20 · 3-oy −$20". The window-out ends in the pause before "Va" |
| **F1** 6.15–7.62 | "Va bundan siz nima olasiz" | right of his head: a cream question card (Claude tile + grey "Pro") with **"Bundan nima olasiz?"** word by word in serif and an orange "?" disc wobbling in on "olasiz" |
| **B2** 7.62–24.10 | | window-in, revealing claude.ai (rail + composer, drawn 1.2×) |
| 8.64–9.45 | "**Fable** modelini" | the composer's model chip opens the model menu (Fable · Opus · Sonnet · Haiku, no versions). The Fable row lights, gets ✓ on "modelini", and the chip now reads **Fable** |
| 9.64–12.43 | "**haftalik** … **bir** martalik, **uch** martalik ishlatib koʻrsangiz" | a "Haftalik" week strip lands above the composer (Du Se Ch Pa Ju Sh Ya). On "bir" one day lights with Claude's spark ("1 marta"), on "uch" two more ("3 marta"), ✓ on "ishlatib koʻrsangiz" *(see question 2)* |
| 13.10 | (pause) | push to the next scene |
| 13.59 | "uning **ichida**" | a big cream **Pro** container opens: header with Claude tile, serif "Pro", grey "$20 / oy", and on the right an orange **"Pro planni olish"** button |
| 15.33 | "**Claude Code**" | tile 1: a small ink terminal window (Claude's spark + "Claude Code", a `>` prompt typing `claude`), titled **Claude Code**, with a grey padlock in its corner |
| 15.91 | "**Connector**" | tile 2: **Connectors**, with Notion · Calendly · GitHub rows whose switches flick on in a wave, padlock |
| 16.93–19.77 | "Claude'ning **90** foizi, **99** foizi … funksiyalarini" | tile 3: **Funksiyalar**, a ring gauge that rolls to **90 %** on "90" and on to **99 %** on "99", padlock |
| 20.59–21.79 | "mana shu **Pro planni olish**" | the cursor flies to the button, the header's "Pro" lights, and the button is clicked on "olish" |
| 22.41–22.94 | "**ochsangiz boʻladi**" | the three padlocks spring open in a wave and turn into green ✓; the tiles go green-edged. Held until the window-out (23.55–24.10, in the pause between his two "Pro planni") |
| **F2** 24.10–end | "Pro planni ochganingizdan soʻng, sizga **Claude limit** beradi" | left of his head: a cream card. A green "Pro ✓" chip on "Pro planni"; Claude's tile + serif **"Limit"** on "Claude limit"; an orange meter fills to full on "beradi". **Held to the end** for 9cld |

## Sound

clusag5's synths (`sfx.py` from 1cld), about 30 sounds (~1.1/s): swish on each window move and the push, pop on arrivals ($20, the card, the tiles, the limit), tick on the toggle, each month chip, each day and the switches, click on the button, ding on each ✓ moment, thump on the padlocks springing open. Mix ≈ −25 dB peak under the voice at −1.4 dB; the voice is not ducked.

## What we need

Nothing is required. I build with these stand-ins:

1. *(optional)* **A screenshot of the claude.ai Pro price card he had open** (the $17 / $20 page). Stand-in: the card rebuilt in Claude's style.
2. *(optional)* **Claude Code's look**: a screenshot of the Claude Code terminal start screen. Stand-in: an ink terminal drawn in code with Claude's spark.

Everything else is already in the workspace (Claude tile, Notion, Calendly, GitHub icon, fonts).

## Questions (default first; a bare "yes" = build with the defaults)

1. **Opening.** *Default:* his face shrinks into the window from frame 0 while "$20" lands. *Or:* open straight on the page (if 7cld ends held on a plans page).
2. **Fable, "haftalik … bir martalik, uch martalik"** (unclear to whisper; I read it as "you can try Fable once or three times a week"). *Default:* the week strip with 1 and then 3 uses. *Or:* no counts, just a "Haftalik" pill under the Fable chip.
3. **"90 foizi, 99 foizi".** *Default:* the gauge stops at 90 %, then goes on to 99 % (he corrects himself). *Or:* 99 % only.
4. **Ending.** *Default:* back on his face with the small Limit card filling up, held to the end. *Or:* a full limit page held to the end.
5. **"Connector".** *Default:* "Connectors", claude.ai's own name for them. *Or:* "Konnektorlar".

## My wording (not his) on screen

"Oylik · Yillik", "/ oy", "yillik toʻlovda", "har oy", "1-oy / 2-oy / 3-oy −$20", "Bundan nima olasiz?" (from his "bundan siz nima olasiz"), "Pro" (grey label), the model menu (Fable · Opus · Sonnet · Haiku), "Haftalik", "Du Se Ch Pa Ju Sh Ya", "1 marta / 3 marta", "$20 / oy", "Claude Code" terminal text (`claude`), "Connectors" + Notion / Calendly / GitHub, "Funksiyalar", "Limit". **"Pro planni olish"** on the button is his own phrase.

## Words I'm unsure of

None of these goes on screen except where noted: "lekin oylik turadi, siz" (3.3 s), "shu mumkin" (7.3), **"haftalik, yuzichini, bir martalik, uch martalik"** (9.6–11.8; this one is on screen, question 2), "boya aytib oʻtganimdek" (14.5), "tarzi" (19.2).

## Build

`prep.py` (fonts, claude.png, Notion + Calendly, the Lucide icons) → `render.py` on `../clusag_kit/kit.py` (imported; the composer with a Fable chip, the padlock, the gauge and the terminal are overrides in `render.py`) → sheet + full-size stills → `READY` for `_work/cld_queue.py` → `sfx.py` → both muxes into `output/cld/`.
