# Video cl2 (`sources/clauds/cl2.mp4`): montage notes

"clauds" series 2/7. Jev AI kicks the other AIs off cl1's dock, then "200x faster" (rocket) and "200x cheaper" (wallet + coins). Built from the user's dictated brief; the graphics stop at 7 s, per the user.

## Output

| File | Contents |
|---|---|
| `output/cl2_montage.mp4` | voice + 13 tiny sounds (7 of them quiet coin clinks) |
| `output/cl2_montage_no-sfx.mp4` | voice only |

- Specs: 3840×2160, 29.97 fps (30000/1001), 8.24 s (247 frames), H.264 CRF 16 bt709, AAC 256k. This matches the source.
- Frames from 6.81 s (frame 204) to the end are the source frames passed straight to the encoder: no graphics, per the brief ("all the motions end at 7 seconds").

## What he says

"**Jev AI** biz bilgan boshqa sunʼiy intellektlardan **ikki yuz barobar tezroq** va **ikki yuz barobar arzonroq** boʻlganligi sababli koʻpchilikning eʼtiborini tortdi."

Word times: Gemini text + MMS_FA alignment (`_work/cl2/transcript.txt`). **Gemini wrote the first word as "DeepSeek"**; whisper with no prompt hears "Jaffa yai", so he says "Jev AI" (as in cl1, where Gemini wrote "Jeff AI"). Check the first word of a clip by ear or with a second model when it names a product.

## Brief (dictated)

- 0–2 s: the dock from cl1 (the "Mac navbar panel" with the logos). Jev slides in from the right and kicks the logos: pushes them, slides them, removes them.
- ~3 s: "200 times faster": a speed emoji with "200x"; if there's no emoji, generate one.
- From ~4 s, right side: "200x" with the user's wallet (`emojis/wallet.png`) and coins dropping into it.
- No graphics after 7 s.

Choices I made: the speed emoji is Fluent Emoji's 🚀 rocket and the coins are its 🪙 coin (Microsoft, MIT licence; the vector "Color" SVGs, which look like the 3D set but stay sharp at 4K). "200x" is white Urbanist Black, like cl1's white "Jev AI". Everything leaves in the pause before "koʻpchilikning" (6.52–6.80) rather than at exactly 7.0.

## Scenes (constants in `_work/cl2/render.py`)

| ID | Time | What |
|---|---|---|
| D01 | 0.00–2.64 | cl1's glass dock slides up (0.00–0.28) with the 7 AI icons. Jev's pink icon slides in from off-screen right and stops against DeepSeek (0.48–0.80; the dock grows one slot), backs up 52 px (0.82–0.98), then rams left (0.98–1.90, smoothstep): the icons are picked up one by one into a packed chain (10 px gaps) and each is knocked off as it passes the dock's left end (removals at 1.21 / 1.31 / 1.39 / 1.48 / 1.56 / 1.65 / 1.79). Knocked-off icons fly up and to the left (launch 2100 px/s up, gravity 9000 px/s², spin 560°/s) over everything. Jev leans into its motion (up to 11°). The dock's right end follows Jev; then the dock shrinks to Jev, which glides to the centre (1.92–2.26) and grows ×1.45 (1.98–2.32). The dock drops out 2.40–2.64 |
| F01 | 2.63–6.80 | left: "200x" blur-pops on "ikki yuz" (2.63); the rocket flies in from the bottom left along its own 45° axis on "tezroq" (3.33–3.75, overshoot) with four white speed streaks, then hovers with a slight engine rumble while the streaks keep looping |
| F02 | 4.02–6.80 | right: the wallet twist-pops on "ikki yuz" (4.02), "200x" under it (4.12). Seven coins fall from above the frame, spinning, and vanish at the wallet's pocket line; they land at 4.87 ("arzonroq") … 6.07, every 0.2 s, and the wallet squashes on each one |
| — | 6.52–6.80 | everything shrinks and fades out (the right side 0.04 s later) |
| — | 6.80–end | untouched footage |

## Layout (4K px)

- Framing as cl1 (same set and shot): head x 1440–2340, y 160–1200; free zones left of x 1350 (palm) and right of x 2500 (blinds/brick). His right hand comes up at the bottom right around 6.5 s.
- **Dock:** as cl1 (icons 236, gaps 36, padding 36, separator gap 78, radius 106, bottom 44 px above the frame edge). Icon centres at rest x 1083 … 2757; panel x 929–2911. Jev touches DeepSeek with its left edge at x 2885 and ends at x ≈ 1084 before gliding to the centre.
- **Left:** rocket 640 px tall at (740, 800); "200x" Urbanist Black 300 (730 px wide) centred at x 740, baseline 1560.
- **Right:** wallet 700 px tall at (3120, 880) (724 wide), pocket line at 40 % of its height; coins 190 px; "200x" centred at x 3120, baseline 1560.

## Assets

- **From the user:** `emojis/wallet.png` (cropped to its alpha box).
- **Reused (copied):** cl1's squircle dock icons `ic_*.png` and `jev.png`, the Urbanist fonts, the glass code.
- **Fetched:** Fluent Emoji `rocket_color.svg`, `coin_color.svg` (github.com/microsoft/fluentui-emoji, MIT) → `_work/cl2/src/`; `prep.py` renders them with Skia's SVG module to `assets/rocket.png` (1221×1204) and `coin.png` (524²).

## Sounds (`sfx.py`, times from `render.SFX`)

| Time | Sound | Peak | Pan |
|---|---|---|---|
| 0.78 | tick (Jev arrives) | −29 dB | right |
| 1.28 | soft low thud (the ram) | −28 dB | slightly left |
| 2.02 | soft pop (Jev grows) | −28 dB | centre |
| 2.67 | soft pop ("200x") | −28 dB | left |
| 3.33 | swish (rocket) | −29 dB | left |
| 4.07 | soft pop (wallet) | −28 dB | right |
| 4.88 … 6.08 | 7 coin clinks, every 0.2 s | −33 / −32 dB | right |

## Easy to change (constants at the top of `_work/cl2/render.py`)

- **Kick:** `JEV_IN`, `WINDUP`, `WIND`, `RAM`, `OVERSHOOT`, `G_C`, `GRAVITY` (plus the launch speeds in `icon_state`), `RECENTER`, `JEV_GROW`, `JEV_MAG`, `DOCK_OUT`.
- **Sides:** `FAST_TXT`, `ROCKET_IN`, `ROCKET_C`, `ROCKET_H`, `WALLET_POP`, `CHEAP_TXT`, `COIN_LAND`, `COIN_FALL`, `WALLET_C`, `POCKET`, `OUT_SPAN`.
- **Sounds:** `SFX`.

## Template candidates

- **Newcomer kicks out the incumbents:** a new app slides into a dock, backs up, rams the row; the icons pile up and get knocked off the end, tumbling away; the dock shrinks to the newcomer.
- **Coins into the wallet:** an emoji wallet with coins falling into its pocket (clipped at the pocket line) and a squash per coin. Use it for "cheaper / saves money / earns".

## Feedback

- (no feedback on render 1 yet)
