# Reel breakdowns: the 5 reference reels, beat by beat

The five reels are in `sources/REELS/Guidline-source/1–5.mp4`. All are by one English-speaking creator in the AI-tools niche, downloaded from Instagram (720×1280, 30 fps). They are references only: never crop graphics out of them. The style summary is `files/REELS_reference_learnings.md`, and the layout diagram is `anatomy.jpg` in this folder.

How the numbers were made:
- **Layout cuts:** frame-difference analysis (`analyze.py` → `N_cuts.txt`). They are exact to the frame.
- **Words:** faster-whisper large-v3 (`transcribe.py` → `N_words.txt`). Times are good to about ±0.1 s.
- **On-screen content:** read from the 2 fps sheets (`sheets/`), frame strips (`strips/`) and full-resolution stills (`stills/`).
- **Sound:** Gemini 3.1 Pro listened to each reel (`N_sound_gemini.json`). Its times are approximate (±0.5 s), and it wrote reels 4 and 5 in m.ss form. Only the music bed and the whooshes on cuts were confirmed by measurement (`audio/`).

Layout names:
- **SPLIT:** card on top, caption, speaker in a rounded window at the bottom with his head popping out.
- **TAKEOVER:** card on a blurred copy of itself, no speaker.
- **WHITE:** flat white, either a chapter card or a white takeover.
- **CLOSE-UP:** full-frame face crop.

---

## Reel 1: "Clone Any App With Claude Code" (38.4 s)

| | |
|---|---|
| Accent | blue `#0083FC` |
| CTA keyword | "Clone" (yellow) |
| Segments | 10, one every 3.8 s on average |
| Time split | split 42 %, takeover 42 %, white 5 %, close-up 11 % |
| Script | hook → name + "not just another…" → "first it'll… then… then… plus… finally…" → CTA |

| Time | Said | Layout | On screen and motion | Sound (Gemini) |
|---|---|---|---|---|
| 0.00–1.70 | "You can now clone any app with Claude Code," | SPLIT (hook) | Title "Clone Any App With / [Claude Code]" builds in 0.45 s: words fade in 2–3 frames apart, and the blue box grows from a line before its text fades in. Card: paid apps (Photoshop, Premiere Pro, Notion, Calendly) with small arrows down to free alternatives (Photopea, DaVinci Resolve, AppFlowy, Cal.com). The icons pop one by one, 2–4 frames apart, with a vertical blurred slide. Captions: "you can now / **clone** any app / with / Claude Code" | music from 0:00 |
| 1.70–3.73 | "so you never have to pay for a subscription again." | WHITE (title stays) | The card fades up empty, then fills with "Subscriptions · billed monthly": Creative Cloud Pro $69.99, Photoshop $22.99, Premiere Pro $22.99, Notion $10, Calendly $10, total $135.97. Every price rolls to $0 and the total becomes a big "$0". Caption: "for a **subscription**" | whoosh, cash register on "$0" (~3.1 s) |
| 3.73–10.70 | "It's called Replica, and it's not just another reverse engineering repo, but a collection of 11 skills that help you build a better version of any app you're paying for," | TAKEOVER | The GitHub repo page (owner / replica-skill, Code · Issues 6 · Pull requests, Fork 797, About) gets a blue selection on "replica-skill". It blurs into the README "The Replica skill", where sentences highlight as they are said. At 6.67 it **pushes left** (0.3 s, motion blur) to a card where a black badge rolls 10 → **11**, then "skills" and a grid of 11 slash commands (/replica-recon, -architect, -design, -build, -backend, -test, -diff, -entrepreneur, -brand, -launch, -deploy). It pushes back to the README, where "fixes it in yours, so you have an app you can sell" highlights. Accent words: Replica, reverse engineering, better version | whooshes on the pushes; "marker" squeaks on the highlights |
| 10.70–11.57 | "completely free." | CLOSE-UP | "completely" in white serif italic. "free" in bold yellow fades in under it with a glow that blooms over 0.2 s | |
| 11.57–16.40 | "You just install it in your Claude Code and point it at any app, and first it'll map out every screen and feature." | SPLIT | Terminal "claude — my-app" with the Claude Code welcome box. It types "/plugin marketplace add …/replica-skill" → "Successfully added marketplace", then "/plugin install replica-skill@replica-skill" → "✓ Installed replica-skill · 11 skills", then "/replica-skill:replica-recon calendly.com" with a spinner, then "Mapping every screen and feature…". At 15.0 it becomes the Calendly flow map: page thumbnails Home → Event types → Booking page, plus Recaps and Contacts, joined by blue arrows, with a counter rolling to "18 screens · 7 flows". "Claude Code" in the caption glitches in | whoosh, keyboard typing |
| 16.40–22.47 | "Then it'll read through the reviews on the App Store, G2, and even Reddit to find out what users hate so it knows what to fix." | TAKEOVER | First the App Store page "Calendly: Meeting Scheduling · 4.8 · 56K ratings", which scrolls to the bad reviews ("Terrible customer service", highlighted red). Then three cards stack:<br>• the App Store review<br>• the G2 tags (Calendar Integration 87, Missing Features 53, Calendar Issues 46, **Expensive 38** ringed, Scheduling Issues 34)<br>• a Reddit post ("No way im gonna pay calendly $100/year, made an alternative…", highlighted red)<br>On "fix", blue pills attach to each card: "✓ fix: one-tap cancel", "✓ fix: flat pricing", "✓ fix: no bloat". Accent words: App Store, Reddit, reviews, fix | whoosh per card, marker |
| 22.47–26.63 | "Then it'll start rebuilding it one screen at a time, solving those problems along as it goes." | SPLIT | "replica-build", "screen 1 of 18" with a progress bar. Phone wireframes go from skeleton to filled (Today, Event types, Book a time, Plans, Billing) and slide along as the counter steps 1 → 5 of 18. The fix pills from the reviews reappear under the phones | whoosh |
| 26.63–29.57 | "Plus it adds the backend and tests every flow and screen for bugs." | TAKEOVER | Terminal: "/replica-skill:replica-backend ✓ Sign up and login ✓ Google Calendar sync ✓ Stripe payments ✓ Reminder emails", then "/replica-skill:replica-test" with lines that turn "pass" one per beat. It ends on a blue pill: "✓ 7 flows pass · no S1 or S2 bugs" | whoosh, dings on the ✓ |
| 29.57–35.00 | "Finally, it'll even give it its own branding and package it up for you, so you end up with a better app that looks completely yours." | SPLIT | "replica-brand": the name field "Untitled app" types "Slotted", the palette swatches turn orange, and an "S" logo appears. It pushes to an App Store-style card: "Slotted · Scheduling, minus the bloat · by you" with GET, three phones and pills "✓ landing page ✓ store listing ✓ live on your domain". On "yours", "by you" gets an orange ring | whoosh, typing |
| 35.00–38.37 | "So if you want to try it, just comment clone down below and I'll send you the link directly." | CLOSE-UP (CTA) | "so if you want" → "to try it" → "comment" (serif italic) → **"“Clone”"** in yellow with a glow, landing about 0.2 s after the spoken word and held to the end | |

Sources:
- Real pages, rebuilt large: GitHub repo + README, App Store reviews, G2 tags, a Reddit post.
- Official app icons.
- Everything else is invented explainer UI: the subscriptions list, the terminal, the flow map, the wireframes, the brand card and the store card.

---

## Reel 2: "Remove Your TV's Ads With Claude Code" (37.0 s)

| | |
|---|---|
| Accent | blue |
| CTA keyword | "TV" (yellow) |
| Segments | 9, one every 4.1 s |
| Time split | split 36 %, takeover 54 %, close-up 10 % |
| Script | hook → "it's blowing up" → origin story (a post) → what it did → it became a repo → how you use it → "works with 170+ TVs, one command to undo" → CTA |

| Time | Said | Layout | On screen and motion | Sound |
|---|---|---|---|---|
| 0.00–2.00 | "People are now hacking their TVs with Claude Code to" | SPLIT (hook) | Title "Remove Your TV's Ads / [With Claude Code]". Card: a photo of a TV full of ads, then its launcher. Accent: TVs | whoosh |
| 2.00–5.03 | "remove all the bloatware and the ads, and it's blowing up on the internet right now." | TAKEOVER (dark blue backdrop) | The X post card with BEFORE / AFTER screenshots. It zooms into BEFORE (ad rows ringed red), slides to AFTER (Netflix launcher), then shows the post footer "10:51 AM · Oct 17, 2026 · **8.2M Views**" (highlighted) with 882 / 1.5K / 34K. "ads" glitches in (RGB split). Accent words: bloatware, internet | whoosh ×2 |
| 5.03–7.83 | "It started when someone on Twitter gave Claude Code their TV's model number." | SPLIT | The post text card. "Gave Claude Code the model number" gets a selection sweep (6.47–6.70 s). Accent words: Twitter, model number | whoosh |
| 7.83–15.33 | "It found the TV on Wi-Fi, removed all 25 of the bloatware apps and sponsored ads and all the tracking codes, and even built a new home screen entirely from scratch." | TAKEOVER | Terminal "claude — parents-tv":<br>• "> Xiaomi Mi TV 4A"<br>• Bash(arp -a \| grep -i mitv) → 192.168.1.50 + a blue "on Wi-Fi" pill<br>• Bash(adb connect …)<br>• "Disabling 25 packages": a red pill counts 0/25 → 25/25, then turns into a blue "✓ 25 disabled"<br>Three pills fill (bloatware apps 14/14, sponsored ads 7/7, tracking 4/4) while a list grows: red ✗ + struck package name + plain label (Mi channels, promo content, analytics…).<br>At 13.1 it **pushes up** (0.4 s, vertical blur) to two photo cards: the new "Vibe coded with Claude Code" launcher, and a photo of the TV's app menu | whoosh per card |
| 15.33–20.00 | "And it turned into a free GitHub repo that now lets anyone do the same with over 16,000 stars." | SPLIT | The GitHub repo card (Issues 42, Pull requests 63, Fork 2.6k, Star 23.4k). The About line "Debloat any Android or Google TV over Wi-Fi and get an Apple TV-style home." highlights. The Star button gets a blue ring, the card dims about 40 %, and a counter pill rolls "**23,400** stars on GitHub" (18.40–19.33): linear to 16,000 (the spoken figure), then easing out. It turns blue with a glow on landing | whoosh |
| 20.00–24.17 | "Just paste one prompt into Claude Code with your TV model, and it'll remove everything you don't want," | TAKEOVER (light → dark) | The README "The prompt": the card settles from a slight zoom, "Paste this into Claude Code" highlights, and the **cursor** glides to Copy, clicks, and shows "Copied!". At 21.0 it pushes left to the Claude Code terminal with the pasted prompt (the model slot fills "Xiaomi Mi TV 4A"). It asks "Found your TV at 192.168.1.50. Which apps do you use?" and a checklist fills: Netflix keep, YouTube keep, Prime Video keep, then PatchWall ads, Mi TV channels, Mi Music and Xiaomi analytics struck "disabled". "remove" glitches | whoosh ×3 |
| 24.17–28.20 | "then install a clean home screen that looks just like Apple TV, or you can even code your own." | SPLIT | A drawn TV (bezel + stand) shows "Installing launcher · 471 KB", then a clean launcher (5:02, Netflix / Prime Video / YouTube tiles) and a small pill "looks like  tv". Then a community build: "What people built · <user>/widgetv" on another TV. Accent words: clean, Apple TV, code, own | whoosh ×2 |
| 28.20–33.30 | "It already works with over 170 TV models, and if you don't like it, you can restore everything back with just one command." | TAKEOVER | The README "Supported TVs" table scrolls, blurs, and a counter "**232** TV models" rolls over it (73 → 229 → 232). Then a terminal "zsh — cleanyourtv": "# Restoring your TV", the typed restore command, "✓ 25 packages re-enabled ✓ stock launcher back", and a big blue ✓ circle: "Back the way it was". Accent: one command | whoosh ×2 |
| 33.30–37.00 | "So if you want to try it for yourself, just comment TV down below and I'll DM you the link directly." | CLOSE-UP (CTA) | "to try" → "for yourself" → "comment" → **"“TV”"** in yellow with a glow | |

Sources:
- The original X post (its text and the user's TV photos).
- The GitHub repo (About, prompt, supported-TVs table) and a community repo's photo.
- Invented: the terminals, the checklist and the TV launcher mock.
- Note: the screen shows the live numbers (23,400 stars, 232 TVs) while the voice says the rounded "over 16,000" and "over 170".

---

## Reel 3: "Claude Is Insanely Good At Motion Graphics" (35.1 s)

| | |
|---|---|
| Accent | blue |
| CTA keyword | "Sound" (yellow) |
| Segments | 11, one every 3.2 s |
| Time split | split 38 %, takeover 27 %, white 22 %, close-up 13 % |
| Script | hook "X is now insanely good at A, **but** B still sucks" → "to fix that, use these 3 free tools" → "the first… the second… and finally…" → CTA |

| Time | Said | Layout | On screen and motion | Sound |
|---|---|---|---|---|
| 0.00–3.30 | "Claude has now become insanely good at motion graphics and video editing," | SPLIT (hook) | Title "Claude Is Insanely Good At / [Motion Graphics]". Terminal: types "make a launch film for Tessel in Remotion" → Write(src/acts/Act1Pit.tsx), Write(Act2Mark.tsx), Write(Act3Prompt.tsx), Bash(npx remotion render), and the rendered frame "Your week doesn't fit." appears in the card. At 3.0 the title fades out and the card moves up. Accent words: insanely, motion, video editing | typing |
| 3.30–5.03 | "but the sound effects it adds still suck." | TAKEOVER | An editor UI, "tessel-launch · timeline" + "Claude Code" badge: a preview, V1 film and A1 SFX tracks, playhead, level meters. It zooms to the SFX track, where four clips are ringed red with offsets ("−13f", "+11f"). Backdrop: the giant blurred letters of "doesn't fit". "suck" glitches | swoosh |
| 5.03–10.70 | "To fix that, use these three free tools that add professional sounds to your timeline at the right place and the right level, just" | SPLIT | The timeline again. The "tessel" logo frame plays, blue SFX markers drop onto the tracks, the clips slide to the markers and the level meters move. Accent words: three free, professional, timeline, place | swoosh |
| 10.70–11.80 | "like a pro editor would." | CLOSE-UP | "just" → "**editor** would" (blue italic on the face) | |
| 11.80–13.97 | "The first is Openverse API, which gives your" | WHITE (chapter) | "Tool Number [One]" + the openverse.org card (yellow hero "Explore more than 800 million creative works") + the caption "Openverse API" in ink | swoosh |
| 13.97–18.40 | "AI agent access to over 5 million high-quality sound effects that it can search and download on its own." | TAKEOVER | The openverse logo + an odometer counter "**5,220,123** audio files, free to use" above a terminal with an "Openverse API" badge:<br>• "> find a whoosh for the logo reveal"<br>• "● Openverse API free · no key needed"<br>• GET /v1/audio/stats/ → 5,220,123 audio files<br>• GET /v1/audio/?q=whoosh → 248 results<br>• a result list with waveforms (Deep Whoosh #1 selected)<br>• "Download deep-whoosh-1.mp3 · saved"<br>Accent words: 5 million, high quality, search, own | typing, swooshes |
| 18.40–20.07 | "The second is RealSFX, which" | WHITE (chapter) | "Tool Number [Two]" + the timeline card + "Real SFX" | swoosh |
| 20.07–24.53 | "studies your timeline, finds each moment that needs a sound, and adds one at the exact frame." | SPLIT | Timeline: "analyzing the timeline" with the playhead sweeping. A motion curve draws with peaks, labelled markers (whoosh, hit, pop…) drop on each peak, and SFX thumbnails snap into the A1 track under them. Accent words: studies, timeline | swooshes |
| 24.53–28.33 | "And finally, if it still can't find the right sound effect, use Earshot to generate a brand" | WHITE (chapter) | "Tool Number [Three]" + the Openverse search "We couldn't find anything for 'reversed glass shatter into a soft chime'" (highlighted red on "can't"). Then the "earshot 0.3" logo card + github.com/…/earshot, with the caption "Earshot / to generate a brand" | swooshes |
| 28.33–31.50 | "new one in code, or even a whole sound kit that fits your project." | TAKEOVER (blue backdrop) | The chapter card continues as the background darkens. The Earshot banner "every sound is **code**." (shapes with bezier handles) sits over a terminal typing "earshot sfx render whoosh_fast/crisp -o w.wav" → "✓ w.wav · 1 new take". Then a 3×3 kit grid (text, key, land, whoosh, **earshot kit**, snap, hit, tick, pop) fills with waveforms, with "earshot kit init --preset calm …". Accent words: sound kit, project | typing, swooshes |
| 31.50–35.10 | "So if you want all three of these, just comment sound down below and I'll send you the links directly." | CLOSE-UP (CTA) | "so if you want" → "all **three**" → "comment" → **"“Sound”"** in yellow | |

Sources:
- Real pages: openverse.org (site + search page) and the Earshot GitHub repo (its banner).
- Invented: their own "Tessel" launch film made in Remotion, the timeline editor UI, all the terminals and the kit grid.
- This reel says outright that the creator makes motion graphics with Claude Code + Remotion. Their own reels are almost certainly built the same way.

---

## Reel 4: "Every AI Video Model, One API" (Higgsfield, 34.0 s)

| | |
|---|---|
| Accent | Higgsfield **lime** `#D9EC2F` (box, accent words, card edges, CTA) |
| CTA keyword | "Access" (lime-yellow) |
| Segments | 11, one every 3.1 s |
| Time split | split 25 %, takeover 44 %, white 11 %, close-up 20 % |
| Script | hook "X put all the best Y in one place" → roll call → "here's why that's a big deal" → benefits → CTA ("the cheapest API provider"). It reads as sponsored or affiliate (cards marked "UP TO 75% OFF", "Higgsfield Exclusive") |

| Time | Said | Layout | On screen and motion | Sound |
|---|---|---|---|---|
| 0.00–2.63 | "Higgsfield put all the best video and image models in one place," | SPLIT (hook) | Title "Every AI Video Model / [One API]" with a lime box. The card plays AI sample clips: a giant mask whose eyes turn red, a figure on a wall, a woman in a subway car. "Higgsfield" is a lime italic with a glow. Accent words: video, image, models | swoosh |
| 2.63–7.07 | "including Genjutsu, Seedance, Kling, Soul, Seedream, and more," | TAKEOVER (warm dark backdrop) | "Higgsfield API · Explore models · UP TO 75% OFF": five playing clip tiles (higgsfield/Genjutsu, bytedance/Seedance 2.5, kling/Kling 4.0 NEW, higgsfield/Soul, bytedance/Seedream 5.0) and a "50+ MODELS" tile. **Roll call:** each tile gets a lime ring on its name, and the caption is the name alone in lime italic. On "and more" the 50+ tile fills lime | swooshes |
| 7.07–8.40 | "all behind a single API." | SPLIT | The grid card fades in, then shrinks into the middle of a black card and turns into the lime pill "api.higgsfield.ai" under a heading "ONE API". Accent: single | |
| 8.40–9.47 | "Here's why that's a big deal." | CLOSE-UP | "that's a" → "**big deal**" (lime bold + glow) | |
| 9.47–14.40 | "You can now hook it straight into automations or AI agents, meaning your AI agent can write the script," | TAKEOVER | The open.higgsfield.ai model page "SEEDANCE 2.5" zooms onto "Copy agent prompt", and the cursor clicks it. Then the terminal "claude — higgsfield-pipeline":<br>• "> make a 10s launch clip for the new sneaker, pick the best model"<br>• ● Higgsfield API connected · agent prompt<br>• ● Read brief.md · product, 3 angles, 9:16<br>• ● Writing the script… → Shot 1 macro, slow dolly in / Shot 2 runner bursts past / Shot 3 logo, crane up, with shot thumbnails popping in | click, typing |
| 14.40–16.93 | "pick the model, and generate the entire video itself with" | SPLIT | A "Pick the model" list (Genjutsu, Seedance 2.5, Kling 4.0 ●, Soul 2, Seedream 5.0) → "✓ selected", then a playing clip card "kling-4.0 · ✓ completed" (a diver) with a progress line. Accent words: model, entire video | |
| 16.93–19.77 | "camera controls and character consistency built right in." | TAKEOVER (light backdrop) | Higgsfield's own marketing graphics: "START · MIDDLE · END" frames (controls), then "OMNI REFERENCE" with a playing character clip (consistency) | |
| 19.77–21.87 | "That's lethal if you run a content pipeline." | SPLIT | "CONTENT PIPELINE · requests · api.higgsfield.ai": a grid of clips with status pills (processing / queued / ✓ completed) and a lime pill "20 concurrent requests" | |
| 21.87–25.70 | "It also limits copying prompts between tabs and having to switch between any tools at all." | WHITE (takeover) | A prompt card with model tabs (Kling, Seedance, Wan, MiniMax, LTX), all holding the same sneaker prompt. The tabs switch one by one and the prompt field empties. Then the open.higgsfield.ai banner "ONE PLACE · GENJUTSU". "switch" blurs or glitches | |
| 25.70–28.47 | "AI can basically do it all completely self-supervised." | TAKEOVER | Three stacked clip cards (higgsfield/genjutsu, alibaba/wan-3.0-prime, bytedance/seedance-2.5) playing, with progress lines going from "processing" to "✓ completed". Accent words: all, self-supervised | |
| 28.47–34.03 | "So, if you guys want to try this for yourselves, just comment access down below, and I'll send you the cheapest API provider on the market right now." | CLOSE-UP (CTA) | "you guys" → "try this" → "for yourselves" → "comment" → **"“Access”"** in lime-yellow with a glow (5.6 s, the longest CTA) | |

Sources:
- The sponsor: Higgsfield's site and API pages, its marketing art (START/MIDDLE/END, OMNI REFERENCE, ONE PLACE) and the sample videos of each model.
- Invented: the pipeline terminal, the tabs card and the pipeline grid.
- Lesson: when a product is the subject, its brand colour replaces the accent everywhere.

---

## Reel 5: "4 Free Plugins That Run Your Agency" (46.8 s)

| | |
|---|---|
| Accent | blue |
| CTA keyword | "Agency" (green) |
| Segments | 14, one every 3.3 s |
| Time split | split 59 %, takeover 18 %, white 13 %, close-up 11 % |
| Script | hook "your X can now do Y if you install these 4 free plugins" → four rounds of [chapter "the first is…" → what it does → proof number] → CTA |

| Time | Said | Layout | On screen and motion | Sound |
|---|---|---|---|---|
| 0.00–4.97 | "Your Claude Code can now run your entire agency or business for you if you install these four free plugins." | SPLIT (hook) | Title "4 Free Plugins That / [Run Your Agency]". Terminal "claude — ~/your-agency": the welcome box, then it types "run my entire agency or business" → "● Installing 4 free plugins…" with numbered rows 1–4 (avatar, blurred name, ☆ 17k / 160k / 5.1k / 24.5k). A blue ✓ lands on each row, then "● 4 free plugins installed". Accent words: entire, four free plugins | typing, pops |
| 4.97–6.43 | "The first is Google Maps Scraper." | WHITE (chapter) | Hard cut to white. "Plugin Number" fades in word by word, the blue box grows and "One" fades in, and the GitHub card "Google Maps Scraper Kit" fades in. Caption in ink: "Google Maps Scraper" | whoosh |
| 6.43–13.33 | "You just tell it the city and the type of business you want to target, and it'll scrape every lead in your area with their name, phone, email address into a clean list." | SPLIT | Terminal "1/4": types "Scrape gyms in Miami and give me phones, emails and websites", and "gyms" and "Miami" get a blue highlight as he says them → Skill(google-maps-scraper), job: gyms · Miami, FL · 8 lead fields, "Scraping Google Maps…". It pushes to a Google Maps card with red pins and a search circle ("7 → 28 leads scraped"), then to "gyms_miami.csv", where the rows fill (Prestige Miami Fitness Club, Miami Strong Gym…) and the name, phone and email columns highlight on their words. Pill: "✓ Clean list · 8 leads · name, phone, email". Accent words: city, name, email, clean list | typing, pops |
| 13.33–14.93 | "Second is Agency Agents, which" | WHITE (chapter) | "Plugin Number [Two]" + the agencyagents.app card + "Agency Agents" | whoosh |
| 14.93–18.43 | "turns your Claude Code into a full agency with 200 AI employees," | TAKEOVER | The chapter card continues: white fades to the dark backdrop in ~4 frames while the card glides up. The landing page scrolls to the dashboard, and a counter rolls "**232** agents available" on "200". Accent: agency | pop, ticks |
| 18.43–25.70 | "where your sales agents write cold emails, marketers plan your campaigns, engineers build your actual work, and it's already crossed 160,000 stars on GitHub." | SPLIT | The repo's agent files push past one per role:<br>• "Sales Outreach Agent" (title highlighted on "sales", "cold email" highlighted)<br>• "Core Capabilities" (campaign lines highlighted on "marketers")<br>• "Modern React Component Example" (code, highlighted on "engineers / actual work")<br>Then the repo header: the Star button ringed and "**163k** stars on GitHub" rolling on "160,000" | pops, ticks |
| 25.70–26.93 | "The third is LinkedIn Skills," | WHITE (chapter) | "Plugin Number [Three]" + the "12 skills for LinkedIn" banner card + "LinkedIn Skills" | whoosh |
| 26.93–29.23 | "which is a pack of 12 skills to write your posts," | TAKEOVER | The banner card, with a counter pill "**12** skills for LinkedIn" | pop |
| 29.23–33.10 | "comment for you, and even reply in your own voice so clients can start coming to you instead of" | SPLIT | A LinkedIn post (a fictional person asks "How is everyone finding clients right now?"). A comment types itself under a "Comment Drafter" pill, and a reply appears with "✓ In your voice" and "Reply Handler" pills. It pushes to the LinkedIn Messaging inbox, where new messages arrive one by one. Accent words: reply, own voice, clients | pops |
| 33.10–34.10 | "you having to chase them." | CLOSE-UP | "of you" → "to chase" | |
| 34.10–35.70 | "And finally, there's OpenSEO, an" | WHITE (chapter) | "Plugin Number [Four]" + the OpenSEO GitHub card + "OpenSEO / an open-source" | whoosh |
| 35.70–38.23 | "open-source alternative to Ahrefs and SEMrush that" | TAKEOVER | The README "Open source alternative to Semrush and Ahrefs" (highlighted). The **ahrefs** logo tile pops and a red strike draws across it in 4 frames, and the tile dims. The **SEMrush** tile pops and gets struck too | pops |
| 38.23–42.73 | "handles all your keyword research and rank tracking so your business can rank way higher in search results." | SPLIT | A keyword table "Seo Tools" + pill "Find what people actually search for", then the rank-tracking table (rows highlighted). The card dims and "**+14** in a week" rolls on "way higher". Accent words: keyword research, rank, way higher | pops, ticks |
| 42.73–46.77 | "Want to try this for yourselves? Just comment Agency down below, and I'll send you the links directly." | CLOSE-UP (CTA) | "want" → "want to try this" → "for yourselves?" → "comment" → **"“Agency”"** in green with a glow | |

Sources:
- Real pages: four real GitHub repos (Google Maps scraper kit, Agency Agents, LinkedIn skills, OpenSEO), the agencyagents.app site and dashboard, OpenSEO's keyword and rank pages, and the ahrefs and SEMrush logos.
- Rebuilt with fictional people: the LinkedIn post, comments and inbox.
- Invented: the terminals, the map overlay and the CSV.

---

## What repeats in all five

- **Hook:** the same two-line title (ink sans + accent box with serif italic) over the first card. It's built in under 0.5 s and stays for the first sentence only.
- **Close-up beat:** exactly one short close-up (0.9–1.1 s) in the middle of the reel, on its emotional line ("completely free", "like a pro editor would", "that's a big deal", "having to chase them"), plus the CTA close-up at the end.
- **Chapter cards:** a list of N items ("these three tools", "four plugins") gets a white chapter card per item ("Tool/Plugin Number One…"). Each card continues straight into that item's takeover.
- **Proof numbers:** every claim with a number gets a counter pill. It rolls over the dimmed card, turns accent-coloured on landing, and the screen shows the real number even when the voice rounds it.
- **Pacing:** a new visual every ~2 s and a new layout every ~3.5 s. Nothing stands still: cards animate inside even when the layout holds.
- **Visible actions:** cursor clicks, typing, highlights and ✓ marks show the tool *doing* the thing the voice says, step by step, in the order he says it.
