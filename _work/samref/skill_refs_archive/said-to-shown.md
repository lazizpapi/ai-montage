# Said → shown: how sam-styling turns speech into animation

This is the core of the style. The editor never decorates. **Every visual is a literal picture of the sentence being spoken, and each part of it appears on the word that names it.** This file teaches the method (§1), the pattern library by type of sentence (§2), and the full beat log of `education/2edu.mp4` with the spoken words next to what is on screen (§3).

Word times in §3 come from an automatic transcript of the whole video (whisper small, line starts accurate to about ±0.5 s; names like Higgsfield and Gadzhi corrected by hand) matched against frames sampled every 2 s in the first 8 minutes and the last 2, every 4 s elsewhere. Treat them as "which sentence", not as frame-exact.

---

## 1. The method: read the sentence, then ask five questions

For each sentence in the transcript:

1. **What is the noun?** If he names a thing that exists (an app, a file, a folder, a font, a price, a video), **show that thing itself**, clean and big: the app icon, the real UI rebuilt, the folder, the font name set in that font, the reel itself.
2. **Is it a list or a count?** ("three things", "10 principles", "the four styles") → a row or map of N tiles; reveal **one tile per item as it is spoken**; when he later talks about item k, return to the same map and light up tile k.
3. **Is it a process?** ("first... then... finally", "I head into..., search..., download...") → replay the process as a **screen rebuild**: cursor moves, icon opens, text types, files drop in. One action per clause.
4. **Is it a claim or a feeling?** ("it's special, it's artistic", "that's an easy $3,000") → **text on screen**, short, with one italic-accent word; numbers get shown big.
5. **Is it a description of how something looks or is built?** ("applies a light paper texture, darkens the edges") → show the object and **annotate it**: a callout label with a curved arrow per property, each appearing on its word, while the property is *applied live* to the object (the texture fades on, the edges darken).

If none apply (connective talk, jokes, personal aside, transitions like "but without further ado"), **stay on the face** with nothing, or only a small caption. Face-only time is the rest between ideas; it makes the pages feel earned.

Other rules that follow from the reference:
- **A visual lasts exactly as long as its sentence.** When the topic sentence ends, the page leaves. Hold times run 2 s (a one-phrase claim) to 10 s (a described design), longer only for screen rebuilds.
- **Build inside the page, do not cut between pages**, while the sentence continues: clause 1 puts the object, clause 2 adds label A, clause 3 adds label B.
- **Show the example of the thing while naming the thing.** "Line and text animations" is said over an actual line-and-text reel playing, not over a title.
- **Repeat the map.** The numbered node map comes back before every principle (at 1:18, 2:00, 2:28, 2:56, 3:20, 3:58, 4:10, 4:58, 5:22, 5:34): a 1–2 s return that says "we are here now", then into the example.
- **Use the same picture to prove and to explain.** First the reel plays as-is (proof), then the same reel is frozen on the desk and taken apart (explanation), then it plays again finished.
- **When he quotes someone or reads a prompt, the words are typed on screen** in the place they would really be typed (the prompt box, a script card labelled "Arthur's script").
- **Before/after and contrast are side by side:** bad on the left labelled plainly ("AI slop"), good on the right ("Viral edit"), an arrow between.
- **Money and time are always shown as numbers**, large, in a card that looks like where the number lives (a plan card, a price tag, a time list).
- **The call to action is shown as its button.**

## 2. Pattern library: sentence type → design → motion

| # | He says (type) | Design | Motion, in order | Seen at |
|---|---|---|---|---|
| 1 | "In this video I'll show you how I made **this**" (the result) | Three finished reels as rounded 9:16 cards over a blurred wall of thumbnails; middle one bigger | Wall drifts slowly; cards swap content every ~1.5 s; hard cut to face | 0:00, 3:52, 5:54, 11:48 |
| 2 | "You **won't need** X and Y" (negation of tools) | Big caption beside the face with *won't* in blue italic; the two app icons with names under it | Words fade in one by one; icons pop on their names | 0:04–0:08 |
| 3 | "The **only** thing you need is your Claude plan" | Same slot: `The *only* thing` + the single app icon | Previous icons leave, new line types in | 0:08 |
| 4 | "First I'll..., then I'll..., finally I'll..." (roadmap) | One full page per part: `Chapter N` title, subtitle with one italic word, and **a miniature of what that chapter contains** (node map / Claude window / 3-step icon row with thumbnails) | Title fades up, subtitle writes in, miniature builds piece by piece, slow push-in; each sub-item ("plan the edit", "create the animations", "premium sounds") lights its icon as spoken | 0:14–0:32 |
| 5 | "By the way, check out **(product)**... link is down below" | Face stays; product thumbnail card on the right among a blurred collage; then `The link is *down below*` with a small blue arrow badge above the course image | Collage blurs, the product card sharpens and scales up; text line fades in | 0:36–0:44, 20:50 |
| 6 | "Let's dive in" / start of a section | Lower-third: `Chapter One` in white serif italic + small sans sub-line, bottom-left over the face | Writes on left to right, underline flourish, holds ~4 s, fades | 0:46, 7:48, 11:44 |
| 7 | "It's **A**, it's **B**, it's **C**, and it's **D**" (adjective list) | The example reel on the left as a tall card; bullet list on the right, each line `It's *word*` with the adjective in blue italic | Each bullet fades in on its adjective; earlier bullets stay | 0:56–1:00 |
| 8 | "Clients pay **$100** per video... **$3,000** a month" | Face with a wall of reels on the left and a big `$1...` number counting | Number counts up as he says it | 1:00–1:06 |
| 9 | "It boils down to **10 principles**" | Page title `10 fundamental editing *principles*` over a row of 10 small numbered tiles | Title blur-in, tiles appear left to right, all dim | 1:10–1:16 |
| 10 | "The **first** principle is ... on-screen captions" (naming item k of a list) | The node map zoomed on tile k: thumbnail, number badge, label under it | Camera slides to tile k, it lights up (blue glow, fracture lines), neighbours dim | 1:18 and before every principle |
| 11 | "He uses two kinds of fonts: a simple sans **for the main text**, in this case **Inter**; a serif **for the special text**, **Playfair Italic**" | The reel on the right; on the left a small description line with a curved arrow to the exact text in the reel, then the description is **replaced by the font's name set in that font, large** | Arrow draws from label to target; description cross-fades to the name; second arrow and label for the second font | 1:24–1:34 |
| 12 | "What makes it special is **the way he places it**... he looks at the line... picks the most important words... places them in the centre... the other words smaller around" | A white "Arthur's script" card with the sentence; the important word gets a **yellow highlight**, the line a blue one; an arrow goes from the card to the reel where that word is big and centred | Cursor moves over the card; highlight sweeps on "picks out the most important words"; the reel zooms in on the word on "places them in the centre" | 1:36–1:52 |
| 13 | "By combining these two... we get designs **like these**" | Face left, title line with *placement logic* in italic, three example reels in a row on the right | Reels slide up staggered; face blurs briefly as they land | 1:54–1:58 |
| 14 | "He divides his script into segments and finds b-roll that shows what he's talking about" | Three columns: script line above, matching b-roll clip below, the keyword set on the clip | Columns appear one by one with their line | 2:02–2:06 |
| 15 | "If he mentions **fighting**, he finds b-roll of a guy fighting" | One reel card + the script card beside it with *fight against* in blue italic, arrow from text to clip | Text types, arrow draws, clip plays | 2:06–2:12 |
| 16 | "He applies a **light paper texture**, **darkens the edges**, **blurs the edges**" (a list of treatments) | The clip on the left, three labels stacked on the right, each with a curved arrow to a point on the clip | One label + arrow per phrase; the effect is applied to the clip at the same moment | 2:12–2:20 |
| 17 | "Then the text is placed on top" | Same clip; the keyword appears with a **selection bounding box** (corner handles), like in an editor | Box appears, text scales into it, box fades | 2:20–2:28 |
| 18 | "He uses **paintings**... it's pure art" | Face right, three painting reels on the left; then they take the whole desk | Cards fade up, then the page takes over with the three bigger | 2:30–2:36 |
| 19 | "He applies a **paint** and **rough paper texture**" | The painting card with two small white **effect chips** (icon + name: `Paint texture`, `Rough paper texture`), like dragging an effect onto a clip | Chip slides onto the card and the texture appears | 2:40–2:44 |
| 20 | "tops it off with a quick camera slide-in" | The finished painting reel plays alone, centre | Plays the real animation | 2:44–2:52 |
| 21 | "We start with either a **black or white background with paper texture**... he draws a **line in accent blue**... places **text to interrupt it**" (build recipe) | Two empty cards side by side (dark and white), built up step by step exactly as described: empty frames → texture chip → blue line draws → text with bounding box | Each step on its phrase; both variants build in parallel | 3:06–3:18 |
| 22 | "Sometimes..., other times..., and sometimes..." (variants) | One card per variant, each annotated with 2–3 labels (`cinematic text`, `white dot`, `illustration` / `line`, `object reveal`) | Card per "sometimes"; labels with arrows on their words; for a short aside the card can sit beside the face instead of taking over | 3:28–3:48 |
| 23 | "understanding these principles is super important..." (aside to viewer) | Face only, then the result cards again | No design during the aside | 3:49–3:56 |
| 24 | "**two quotation marks** around the centre, and text in the middle" | The two background cards; quote marks appear, then the text between them | Marks pop on "quotation marks", text writes on "cinematic text" | 4:00–4:10 |
| 25 | "creates an illustration, let's say **a person**, places it on white paper in a **rough, painted, noisy texture**... takes up the **lower half**... bleeds into the upper middle" | Empty paper card + script card; the figure fades in; an effect chip `Rough, painted, noisy`; **dotted guide lines** dividing the card into halves; then an extreme zoom into the texture; then zoom out and text appears on top | One step per phrase: figure → chip → guides on "lower half" → zoom-in on "edges" → zoom-out + text on "cinematic text" | 4:18–4:38 |
| 26 | "a top-down image of a **brain** or a **circular pattern** of thin lines" | Two cards side by side, a label with arrow on each outer side | Left card + label on first noun, right on second | 4:38–4:44 |
| 27 | "uses a rough cloth texture to contrast the character" | One card, light sweep across it, one label with arrow | Label writes on | 4:44–4:52 |
| 28 | "they all follow the same textures, edges, colours" (summary) | Face only | none | 4:52–4:58 |
| 29 | "same background, same characters, but **on one side** with text **on the other**" | Card built from two **layer chips** on the left (`Textured background`, `Abstract character`, each with a thumbnail, like layers in an editor) that fly into the card | Chip 1 → paper appears; chip 2 → figure appears at the side; text appears on the opposite side | 5:04–5:12 |
| 30 | "the last two are rare but useful" + short principle | **Split screen**: face on the right half, the desk with cards on the left half | Vertical split slides in; used when the explanation is brief and he is gesturing | 5:22–5:32 |
| 31 | "a **flat dark background**... **thin white lines that glow**... a **blue ball**... camera following it" | Dark graph card; three labels with arrows, each to its element; the graph line draws and the ball travels | Label per phrase while the graph animates | 5:36–5:48 |
| 32 | "these 10 all come together in one video" | The full row of 10 tiles, all lit; then the finished reel inside an Instagram Reels frame | Row slides through, cut to the reel playing | 5:48–5:54 |
| 33 | Rhetorical question to himself ("then Joseph, **why did you just spend 5 minutes**...?") | Face + the question as a 2-line caption, *5 minutes* in italic | Caption types as he says it | 6:06–6:12 |
| 34 | "if you don't know how to make good videos you'll make **bad videos**" | Face left; on the right three ugly old video windows (grey, old-OS frames) stacked | Windows pop in overlapping | 6:13–6:18 |
| 35 | "you need to understand **what makes designs good**, **what makes it good to watch**, **what makes a good short-form video**" | Face; three white icon tiles bottom with labels `Design`, `Retention`, `Content Psychology` | One tile per clause, left to right | 6:20–6:26 |
| 36 | Sales pitch: "we spent two years building **(course)**" | Wall of course thumbnails, blurred → logo card of the course | Blur wall, then the card scales in sharp | 6:30–6:40 |
| 37 | "It's a step-by-step program that teaches you..." | The sentence itself as the page title with *Step-by-step* in italic; four vertical sample videos under it | Title types; samples rise staggered | 6:40–6:46 |
| 38 | "the cinematic style, the minimal style, the SaaS style, talking head" (named list of products) | One page per name: `Learn the *cinematic* editing style` + that course's thumbnail card and a sample video | Fast carousel: each page ~2 s, blur-swipe between | 6:50–6:58 |
| 39 | "we go deep into the psychology" | Two screenshots of the course platform with captions `Design *fundamentals*`, `Editing *psychology*` | Both rise, captions fade | 6:58–7:02 |
| 40 | "students join as beginners and graduate creating edits like these" | Face right; left a grid of Before/After pairs with `Before` / `After (3 months)` labels | Pairs fade in one after another | 7:02–7:06 |
| 41 | "because of our **$2,000/month blueprint** they make thousands" | Product card in the centre of a wall of testimonial message cards | Wall drifts; centre card sharp, wall slightly blurred | 7:08–7:13 |
| 42 | "our masterclass teaches you **every AI tool**... to create **X videos, Y documentaries, Z edits**" | Course card + three tool chips under it (`Claude`, `Remotion`, `Higgsfield`); then three sample cards each with a caption | Chips pop per tool; cards per named output | 7:16–7:26 |
| 43 | "there's around **two weeks left** before we close" | Face + plain caption | Caption types | 7:27–7:32 |
| 44 | "we dropped the price from **$1,200** to **$299**" | Face left; right the course thumbnail card + a price bar: `$1,200 /year` with a red strike, then replaced by green `$299 lifetime access` and a blue `Buy Now` button with a cursor on it | Strike draws on the old price as he says it; new price swaps in on "$299"; cursor clicks | 7:34–7:40 |
| 45 | "click the link down below" | Face + `Click the link down below` and a pill button under it | Fade in | 7:42 |
| 46 | "this is how you stop getting **slop like this** and get **edits like these**" | Face right; left: an ugly orange card labelled `AI slop` → arrow → a good reel labelled `Viral edit` | Bad card first, arrow draws, good one appears | 8:00–8:04 |
| 47 | "First I head into **Instagram**, search for 20 videos, download them" | App icon alone on the desk with a cursor clicking it → the profile page in a browser frame, the chosen posts ticked with blue check badges → one reel opened large with carousel arrows | Icon pop + click; page scrolls; ticks appear one by one | 8:04–8:14 |
| 48 | "I ask myself: **why this design? why these colours? why these effects?**" | The paused reel on top, blurred; under it three small questions with one italic word each and a tiny sample (a curve icon, three colour swatches, an effect icon) | Each question on its phrase | 8:16–8:22 |
| 49 | "I go to **Figma** and create a new board" | Figma icon + cursor click → the reel on the left, an empty Figma window on the right → the reel's frame is dragged into the board | Icon click, window opens, thumbnail flies across | 8:28–8:38 |
| 50 | "you'll end up with around **130 pieces**" | Full-screen Figma board filling with thumbnails | Zoom out as it fills | 8:38–8:46 |
| 51 | "we take all the text scenes and place them here... zoom in on one and break it down: fonts, colours, sizes, patterns" | Board: a group is boxed and titled; zoom into one frame with red callout lines and notes; a right-hand list of four questions with blue icons | Selection → zoom → the four list rows appear as each is said | 8:50–8:58 |
| 52 | "again and again for every principle until we end up with **this**" | Board zooms out step by step, more grey group panels each time | Stepwise zoom-out | 9:00–9:10 |
| 53 | "so now we have **20 videos** and **a full board**" (recap of assets) | Thumbnail grid + Figma window, then they collapse into two icons: a blue folder and the Figma icon | Windows shrink into icons | 9:22–9:26 |
| 54 | "we head into Claude, **drop in** the videos and **drop in** the board link" | Rebuilt Claude window; the folder icon is dragged into the prompt box and becomes an attachment chip; second chip for the board | Drag with cursor, chip snaps in | 9:26–9:34 |
| 55 | Reading the prompt aloud | The prompt **types in the box in sync with his voice**; the window grows and the camera pushes in as the text gets longer; when he lists "three main things" the window moves left and a numbered list (blue italic 1 2 3) builds on the right, current item white, earlier ones dimmed; at the end a tight zoom on the last lines and the send button | Typing at speech speed; list item per "first / second / third" | 9:34–10:02 |
| 56 | "Claude breaks them down frame by frame and studies the **design**, its **logic** and **where it sits in the script**" | A grid of extracted frames, some highlighted; then three columns titled `Study the animation design` / `Study the animation logic` / `Where it sits in the script`, each with a small demo (still, playing clip with a progress bar, transcript with the line highlighted) | Columns light up on their words | 10:04–10:10 |
| 57 | "builds a huge **library of references**" | Face + a blue folder icon labelled `References`; then a file browser window with thumbnails beside the face | Folder pops, opens into the window | 10:12–10:18 |
| 58 | "it packages everything into this **skill** called ..." | A glowing blue brain icon alone on the desk with the skill's name under it (name in italic, type in sans); then the same icon small over the face | Icon fades up with glow, name writes | 10:30–10:36, 11:00 |
| 59 | "from the **sizing**, the **layout**, the **textures**, the **shapes**, the **colours**" | Face; five white tiles in a row at the bottom, each a tiny picture of that property + label | One tile per word | 10:38–10:42 |
| 60 | "it extracts **225 animations** and saves each into folders" | Folder icon with `225 Animations`, an arrow from a big grid of thumbnails into it; then a file list window | Thumbnails stream into the folder; number shown big | 10:44–10:50 |
| 61 | "the videos are how it learns the **logic**, the board is how it learns the **design**" | Face; folder icon and Figma icon bottom, each with its label and the italic word under it | Left on first clause, right on second | 10:54–10:58 |
| 62 | Showing a tool being used (model choice, search, dragging a clip in) | Rebuilt UI at full screen, only the relevant control, with the real cursor; the dropped file is shown as the actual vertical clip flying into the prompt box | Step per clause | 11:54–12:14 |
| 63 | "start by creating a word-by-word transcript" | Face + the clip card and an audio **waveform card** under it | Waveform draws | 12:20 |
| 64 | Walking through a document (the edit plan) | The real document scrolled and zoomed section by section: one beat card in view at a time, the chosen option outlined in blue, cursor clicking `Use this`; cut back to the face between sections for commentary | Smooth scroll + push-in per paragraph; selected state animates | 13:08–15:36 |
| 65 | "then Claude builds it" (machine working) | The chat window with a **checklist that ticks itself** (`Graph scenes built`, `Line + text scene built`...), small result thumbnails appearing at the right of each row; a browser window on the left when it fetches assets | Rows appear and tick in order; progress bar; final file chip | 16:04–16:56 |
| 66 | "here's the first draft" | Face left, the reel on the right with a small label above it: `First draft` | Face blurs in; reel plays | 16:48–17:00 |
| 67 | Giving revision notes | Chat window left with the numbered notes typing; right the reel paused at that moment with a **blue box around the problem** and a timestamp label under it (`0:11 heavy paint texture`) plus a scrub bar | One note = one timestamp + box | 17:04–17:20 |
| 68 | "is it ready for sound design?" / choices | The chat's own multiple-choice card with the cursor picking an option; then a checklist of sound layers with small icons (`Clicks for text`, `Whooshes for transitions`) | Click, then rows tick | 17:24–17:48 |
| 69 | "and here's the final result" | The finished reel alone, centred on the desk, played in full (about 55 s) with no commentary graphics | none; let it play | 17:56–18:52 |
| 70 | "how long did it take? how much did it cost?" | Face + two-line caption with *long* and *cost* in italic | types | 18:54–18:58 |
| 71 | "the only cost is the Claude plan" | Face left; `The only *cost*` + two plan cards, the used one outlined in blue with a `My plan` chip | Cards rise; outline draws | 18:58–19:02 |
| 72 | "cuts took 15 minutes, planning 15, creating 60, revisions 10, sound 15" (durations list) | `Time *breakdown*` list on the left of the face (he shifts right): icon, label, a thin progress line, minutes at the right; small thumbnails under the big row | Row per item; the minutes count up; the line fills | 19:04–19:22 |
| 73 | "so: 15 min of you, 2 hours of Claude" (summary) | Small three-row panel: `Raw video`, `15 min of planning` with the creator's avatar, `≈ 2 hours Claude creates the edit` with the Claude icon; finished reel beside it | Rows in, key numbers blue | 19:22–19:28 |
| 74 | Prediction / stakes ("in 2027 editors who learned AI will be so far ahead") | Face + bottom caption with the stake phrase in italic | types | 19:42–19:54 |
| 75 | Final CTA | Full page: `With only *14 days* left,` + sub-line + blue pill button with logo and a cursor hovering; then a fast recap of the offer pages (course screenshots, styles, tools, skills grid with labels, testimonials wall), then the price card beside the face (`$1,200` struck, `$299`, button, `Includes all *AI modules*...`), then `The link is *down below*` over the course image | Each recap page ~3 s | 19:54–20:57 |

## 3. Beat log of 2edu.mp4 (spoken line → on screen)

Format: `time | what he says | what is on screen`. "Face" = talking head, nothing added.

### Hook and roadmap (0:00–0:48)
- 0:00 | "In this video I'm going to show you how I created this viral minimal talking head edit" | Result reels, three cards over a blurred wall (pattern 1)
- 0:04 | "using only Claude, and yes, you won't need Higgsfield and you won't need any other paid plugins" | Face right; `You *won't* need` + Higgsfield and Seedance icons (2)
- 0:08 | "The only thing you need is your Claude plan" | `The *only* thing` + icons (3)
- 0:10 | "I'm going to show you how you can set everything up from scratch" | Face + bottom caption, *scratch* italic
- 0:14 | "First, I'm going to break down what this minimal style is made of and teach you the 10 principles" | `Chapter 1 / The full *minimal* style breakdown` + node map; tiles light up in turn (4)
- 0:20 | "Then I'll show you how we train Claude on this editing style" | `Chapter 2 / How we *train* Claude on the editing style` + Claude window, files attached, prompt typed
- 0:26 | "finally I'll show you how to use this skill step by step to plan the edit, create the animations and package it with premium sounds" | `Chapter 3` + three icon steps, each with its thumbnail (plan doc, three scene cards, phone with sound waves) appearing on its phrase
- 0:32 | "By the way, if you're new to AI video editing and you want to learn the basics of how the AI tools work" | Face + caption `Learn the *basics* of how the AI tools work`
- 0:36 | "check out the AI editing fundamentals masterclass inside Ultimate Editors, the link is down below" | Collage of course cards, the masterclass card sharpens; then `The link is *down below*` + course image (5)
- 0:44 | "But without further ado, let's dive right in" | Face, `Chapter One` lower-third (6)

### Chapter 1: the 10 principles (0:48–5:54)
- 0:48 | "first I need to teach you what makes this edit so special" | Face → example reel alone on desk
- 0:52 | "this premium educational editing style looks luxurious and premium. It's special, it's artistic, it's high production, it's addictive to watch" | Reel left + four bullets (7)
- 1:00 | "clients pay editors $100 per short form video... an easy $3,000 a month" | Face + reel wall + counting dollar figure (8)
- 1:08 | "it really boils down to 10 fundamental editing principles" | Reel wall with a blue example, then title + 10 tiles (9)
- 1:14 | "That might seem like a lot, but once we break it down you'll see how easy these are" | Face
- 1:18 | "The first principle... on-screen captions design" | Node 1 lit (10)
- 1:21 | "The text in this style is special because it emphasizes the important words" | Face shifts left, example reel right
- 1:24 | "two kinds of fonts, a simple sans for the main text... Inter... a secondary serif for the special text... Playfair Italic" | Callouts with arrows, then font names (11)
- 1:33 | "what makes the text special isn't the font, it's the way he places it. There's no fixed pattern but there is simple logic" | Face, then extreme close-up of the reel text
- 1:40 | "He looks at the line... five words or less. Picks the most important words, makes them bold... places them in the centre... other words smaller in the gaps" | Script card + highlight + reel with arrow, zoom into "world" (12)
- 1:55 | "by combining these two fonts with that placement logic we get really premium text designs like these" | Face + 3 reels (13)
- 1:59 | "The second principle is his b-roll and text designs" | Node 2 lit
- 2:02 | "divides his script into small segments and finds b-roll that shows what he's talking about" | Three script/b-roll columns (14)
- 2:06 | "If he mentions fighting and resisting, he finds b-roll of a guy fighting" | Clip + script card (15)
- 2:12 | "applies a light paper texture, darkens the edges and even blurs the edges" | Three labels with arrows (16)
- 2:20 | "the text is placed on top using the same cinematic text logic" | Keyword with bounding box, then final clip (17)
- 2:28 | "The third principle... his painting animations, my favourite" | Nodes 2→3, then face + three paintings (18)
- 2:36 | "He finds a painting that describes what he's talking about" | Painting + script card `And I *fell in love* with a girl in San Diego`
- 2:40 | "applies a paint and rough paper texture" | Effect chips (19)
- 2:44 | "adds cinematic text around the main subject... quick camera slide-in to reveal it" | Text with box, then the reel plays (20)
- 2:52 | "This is just the most brilliant way to describe a scene" | Face
- 2:55 | "The fourth principle... line and text animations... a line leads up to the text, gets interrupted, continues" | Node 4 lit, then examples playing over a blurred face frame
- 3:06 | "start with black or white background with paper texture... a simple line in accent blue... cinematic text to interrupt it. The camera tracks where the line goes" | Two cards built step by step (21)
- 3:18 | "The fifth principle... line and illustrations" | Node 5 lit
- 3:24 | "Sometimes the line draws horizontally with a white dot... cinematic text... illustration at the bottom" | Split with face, then one card with `white dot`, `cinematic text`, `illustration` labels (22)
- 3:34 | "Other times he starts with text, draws the line in a zigzag, pans to reveal objects on both sides" | Zigzag card with `line`, `object reveal` labels
- 3:42 | "He uses this one when showing progression" / "line leads straight up to the subject" | Face; then a small card beside the face with a line to a brain
- 3:49 | "understanding these principles is super important if you want stunning results like this" | Face, then result cards (23)
- 3:57 | "The sixth principle is text-centric scenes" | Node 6 lit
- 4:00 | "white or blue background with a very rough paper texture... two quotation marks... cinematic text in the middle" | Two cards built (24)
- 4:10 | "The seventh principle... centre illustration scenes" | Node 7 lit, then three examples on a dark wall
- 4:18 | "takes the main idea... creates an illustration, say a person... white paper background, rough painted noisy texture... lower half... abstract edges... rest of the scene for text" | Build with chips, guides, macro zoom (25)
- 4:38 | "a top-down image of a brain or a circular pattern made of thin lines" | Two labelled cards (26)
- 4:44 | "side profiles of characters... rough cloth texture to contrast" | Head card + label (27)
- 4:52 | "they all fit the look by following the same textures, edges, colours" | Face (28)
- 4:58 | "The eighth principle... side illustration and text scenes... the sides of the screen" | Node 8, then three examples
- 5:04 | "same textured background, same abstract characters, on one side, text on the other" | Layer chips build (29)
- 5:12 | "a half circle with rough cloth texture on the left with clean text rotating around it" | The first card blurs out, a second card with the half circle animates
- 5:18 | "uses these whenever he wants to show two elements at once" | Face
- 5:22 | "the last two are rare but useful. The ninth... object and text scene... paper background, cinematic text, rough reveal animations" | Node 9; split screen with face; card with `paper background`, `cinematic text` labels (30)
- 5:33 | "the tenth principle... graph and statistic scenes" | Node 10; three dark cards beside the face
- 5:38 | "flat dark background with a grid of thin white lines that glow... a blue ball... camera following" | Graph card with three labels (31)
- 5:47 | "these 10 principles all come together in one video" | All 10 tiles, then the reel in a Reels frame (32)
- 5:54 | "in a few minutes you'll watch Claude build these exact scenes" | Face + 3 reels + caption with *those exact scenes* italic

### Bridge and sales (5:58–7:46)
- 5:58 | "instead of figuring it out ourselves we're going to train Claude" | Face
- 6:06 | "why did you just spend five minutes teaching me...?" | Caption question (33)
- 6:13 | "if you don't know how to create good videos you'll only use AI to create bad videos" | Old video windows (34)
- 6:20 | "what makes designs good, what makes this video good to watch, what makes a good short form video" | Three icon tiles (35)
- 6:26 | "so that you can use AI to create stunning videos" | Title line left with three sample cards, face right
- 6:30 | "if you're finding it hard to learn all these viral styles... we spent two years building Ultimate Editors 2.0" | Thumbnail wall → course logo card (36)
- 6:40 | "a step-by-step program that teaches you how to edit viral videos in 2026" | Title + four samples (37)
- 6:46 | "step-by-step courses on the four viral editing styles" | Face + caption
- 6:50 | "the cinematic style, the minimal animation style, the SaaS motion style, talking head videos" | One page each (38)
- 6:58 | "we go deep into the psychology of what makes a good edit" | Two platform screenshots (39)
- 7:02 | "students join as beginners and graduate creating edits like these" | Before/After grid (40)
- 7:08 | "our $2,000 per month editor blueprint..." | Testimonial wall with card (41)
- 7:14 | "if you're impressed with how good AI edits can look, our masterclass teaches every AI tool... Iman Gadzhi videos, Vox documentaries, short-form edits" | Caption + reels, masterclass card + tool chips, three sample cards (42)
- 7:27 | "around two weeks left before we close the program" | Face + caption (43)
- 7:32 | "dropped the price from $1,200 to $299 for lifetime access" | Price card (44)
- 7:42 | "click the link down below and join" | Text + pill button (45)
- 7:46 | "let's go back to the video" | Face, `Chapter Two / How to Train Claude`

### Chapter 2: training Claude (7:48–11:44)
- 7:50 | "let me show you how to train Claude on an editing style... this is the workflow" | Face
- 8:00 | "how you stop getting slop like this and get viral edits like these" | Slop → Viral edit (46)
- 8:04 | "I head into Arthur's Instagram, search for 20 of the most premium videos and download them" | Instagram icon, profile, ticked posts (47)
- 8:10 | "I watch each and break them down from an editor's perspective" | Reel carousel with arrows
- 8:14 | "why this design? why these colours? why these effects? why these animations?" | Questions under the paused reel (48)
- 8:24 | "you'll understand how this style is composed" | Face
- 8:28 | "I go to Figma and create a new board... every scene I like, I screenshot and place on the board" | Figma icon, window, drag (49)
- 8:38 | "around 130 inspiration pieces" | Board filling (50)
- 8:46 | "categorize them into the 10 principles... take all the text scenes... zoom in on one and break it down. Fonts, colours, sizes, patterns" | Group, zoom, callouts, 4-row list (51)
- 9:00 | "do the same for every principle until we end up with this" | Stepwise zoom-out of the board (52)
- 9:12 | "this requires a deep understanding of editing... the board is the most important part" | Face
- 9:20 | "now we have 20 videos and a full board" | Grid + board → two icons (53)
- 9:26 | "head into Claude, drop in the 20 videos and the link to the Figma board" | Claude window with drag-in (54)
- 9:34 | He reads the prompt | Typed prompt + 1-2-3 list + zooms (55)
- 10:02 | "Claude takes those videos, breaks them down frame by frame..." | Frame grid, three columns (56)
- 10:12 | "builds a huge library of references" | Folder, file window (57)
- 10:22 | "Claude goes through the Figma board and understands the logic" | Face, then Figma window with layers
- 10:30 | "packages everything into this skill" | Brain icon + name (58)
- 10:38 | "sizing, layout, textures, shapes, colours" | Five tiles (59)
- 10:44 | "extracts 225 animations... saves each into folders" | Folder + grid, file list (60)
- 10:52 | "reference videos are how Claude learns the logic, the Figma board the design" | Two icons with words (61)
- 11:00 | "that's how Claude mastered the style... how you can train Claude on any style" | Brain icon over face, then face
- 11:06 | "where can you download these skill files... we aren't sharing them" | Face
- 11:14 | "this is exactly what we break down in the AI editing fundamentals masterclass" | Course card collage
- 11:22 | "we teach you how every tool works from scratch... we give you the skills for the Iman Gadzhi style, the Vox style and short form" | Skills page: title `The *skills* for the viral edits you know and love` + four sample cards, the named one labelled as he says it
- 11:32 | "we show you exactly how we train Claude on each of those styles" | Face right, the Claude training session window on the left
- 11:38 | "There's only 14 days left before we close... link is down below" | Caption with a hand-drawn circle around *close*

### Chapter 3: using the skill (11:44–18:52)
- 11:44 | "now that you understand how this style is made and Claude has been trained on it, it's time to put this to the test and create a full edit from scratch" | `Chapter Three / Creating the Full Edit` lower-third; then result reels beside the face, face blurs as they land
- 11:54 | "loading up Claude and setting the model to Opus 5.5, I'm using extra" | Claude window zoomed on the model menu, cursor picks the model then the effort (62)
- 12:00 | "I went on YouTube and found Arthur's podcast... pulled out this clip about the four career patterns" | YouTube results page, the video row highlighted; then the vertical clip alone on the desk
- 12:06 | "I take that clip and drag it into Claude and prompt this: I want you to use the ... skill to edit this short form clip" | Clip flies into the prompt box and becomes an attachment chip; the prompt types as he reads
- 12:16 | "I don't just leave it at that because lazy inputs get you lazy results" | Face
- 12:20 | "my clip has silences baked in that need to be removed" | Face + the clip card and an audio waveform card under it (63)
- 12:24 | "before we edit anything I want to plan out the edit... if you let AI do the planning on its own it's not creative enough" | Face, then caption `Because I've noticed that if you let AI do the planning`
- 12:32 | "Start by creating a word by word transcript at the millisecond level and cut out all silences leaving 30 ms of padding... hand me a document with the script on the right side and text boxes on the left with recommended designs" | The rest of the prompt types in the box at reading speed, slow push-in, app sidebar visible
- 12:50 | "Then I click continue. The first thing Claude does is load up my skill, studies the audio, transcribes it, starts building the document" | Chat: `Loaded up the ... skill`, a to-do list ticking row by row; the transcript lines appearing with timestamps
- 12:58 | "Remember those 20 videos we trained it on? Remember how we told it to study which animations are placed where in the script?" | Face + folder icon `Arthur Brooks references / 20 reference videos`; a dark, dimmed flashback of the three "study" columns from Chapter 2 (a callback reuses the earlier page, desaturated)
- 13:06 | "It uses Arthur's own logic to recommend scene designs" | The document's first page with recommended designs listed beside script lines
- 13:11 | "I open the document, I can read the script and watch the clip on the right side, and on the left select the recommended designs and write my own notes" | Document overview, then zoom on Beat 1: three option cards, one outlined blue, cursor on `Use this` (64)
- 13:18 | "this is the most important step of the whole edit, so stay with me... without a high quality edit plan the animations won't come together" | Face (the warning is said to camera with nothing on screen)
- 13:34 | "This clip opens with Arthur saying there's four career patterns... I keep it on A-roll with captions" | Beat 1 card, option A selected
- 13:42 | "there's linears who go up and up... I pick the graph animation, a line that climbs one step every time he says up" | Script paragraph left, the clip playing right; then Beat 2 options with the graph one chosen
- 13:54 | "There are transitories... I go back to A-roll with captions because he's transitioning into a new type" | Face briefly, then Beat 3 with "Stay on A-roll" chosen
- 14:04 | "I'm going to be a barista and I fell in love with a girl in San Diego. So I go with a painting animation" | Script + clip, then Beat 4 options
- 14:12 | "notice the pattern: whenever Arthur announces a new type we stay on his face; whenever he describes it we show it" | Face
- 14:20 | "expert, slow and steady... A-roll for the first half, switch to a graph midway, a long flat line" | Script + clip, Beat 5
- 14:30 | "my dad had the same job for 42 years. Since he's describing a person I go with the character callout animation" | Scrolling to Beat 6, options
- 14:36 | "spirals, every 7 to 12 years. I chose a centre illustration of a spiral" | Script + clip, Beat 7
- 14:44 | "take their career down to the studs and start again. We tell the story with b-roll so it's easy to feel" | Script + clip, Beat 8
- 14:50 | "The first turn is hardest... leaving the French horn and becoming a scientist. I wrap his point up with an object callout with images of him" | Script + clip (zooming on his face), then options with "Real photos on paper" chosen
- 15:02 | "maybe in 10 years I'll be a circus clown or firefighter. A centred illustration of Arthur with a circle cycling through his options" | Script + clip, Beat 12; he types his own note into the beat's text box
- 15:10 | "for his big point... a line and text animation with the line running through calling, agility and courage" | Script + clip, then Beat 14
- 15:22 | "to be an entrepreneur in the business of life. I end on a text-centric scene with quotation marks" | Script + clip, last beat (blurs out)
- 15:30 | "All I'm doing is using my own experience to choose the scenes... so every scene is balanced and the video flows" | Face
- 15:40 | "I click on copy plan and paste it into the prompt box and ask Claude to build all the animations" | Document top, cursor on `Copy Plan`; chat with the pasted plan chip and the sentence typed
- 15:48 | "if it needs any assets it can use my Chrome browser... and prompt me if there's anything it can't find" | Extra instruction types in the box
- 15:54 | "So again: raw videos go in, the planning document comes out, we plan the edit, we send it back in, and Claude builds it" | Face (a spoken recap with no graphic)
- 16:00 | "Claude analyzes our edit plan" | The document being scanned by a blue highlight band, status chip `Analyzing the edit plan · 15 beats`
- 16:04 | "finds all the references we chose from the reference folder and prepares the exact designs to copy" | Chat with reference thumbnails loading in, each ticked
- 16:12 | "it creates an asset list and goes and fetches them: paintings from Wikipedia, stock footage from Pexels, pictures of Arthur" | Asset list in chat; a browser window opens on the left showing the Wikipedia page as each row ticks, a small orange "Claude" cursor moving in it
- 16:26 | "it starts creating the edit with the A-roll captions. Downloads the fonts from Google, captions the entire video, applies the cinematic text design" | Google page in the browser, then a checklist: `Captioned the full video · 236 words`, `Installed Inter + Playfair Display`, `Applied the cinematic text design`, with three caption stills
- 16:34 | "builds the edit scene by scene: the painting scene, the character scene, the b-roll with text, the element callout, the two graph scenes, the line and text scene, the spiral, the final illustration" | One checklist row per named scene, ticking as he names it, a thumbnail at the right of each row and a preview card playing that scene (65)
- 16:46 | "renders the full video and sends me the first version" | Progress bar to 100 %, `Final Version` file chip
- 16:48 | "the first draft was looking amazing, but the first draft is going to be 60 to 70% of the way there" | Face blurs in, `First draft` reel on the right; `60–70% of the way there` under it (66)
- 17:00 | "I had six simple revisions. First the text design in the first scene... second a rough cut... third the paint texture was heavy... fourth a bad cut at second 24... fifth the spiral needed to stay longer... sixth quotation marks" | Chat left, notes typing one per "first/second/..."; reel right jumping to that moment with a blue box on the problem and a label `0:11 heavy paint texture` (67)
- 17:20 | "I told Claude to make all six changes and it sent back the revised video" | `Applying all 6 revisions...` then `Updated Version` chip; face + `Updated version` reel
- 17:24 | "it asked me if the video was complete and ready for sound design" | The chat's question card with two options, cursor picks `Ready for sound design`
- 17:32 | "remember how Claude has 20 of Arthur's best videos in the reference folder? It used them to figure out which sound effects go where" | Face + folder icon `Arthur reference folder / 20 of his best videos`
- 17:40 | "adds a cinematic music track, clicks for text, highlighters for graphs, whooshes for transitions" | Checklist rows with small icons, one per named sound (68)
- 17:50 | "ladies and gentlemen, this is the final result" | Face
- 17:56 | (the reel's own audio plays) | The finished reel alone, centred on the desk, played in full for about 55 s (69)

### Recap and close (18:52–20:57)
- 18:52 | "I'm sure you're blown away... but you're wondering how long that took and how much it cost" | Face; caption `How *long* did it take? How much did it *cost*?` (70)
- 18:58 | "The only cost was my $100 per month Claude plan, and you could even do it on the $20 plan" | `The only *cost*` + plan cards; Max outlined first, then Pro highlighted on "$20" (71)
- 19:03 | "As for the time, here's the quick breakdown" | Face blurs, `Time *breakdown*` title writes
- 19:06 | "sending in the raw video, making the cuts and creating the planning document took around 15 minutes" | Row 1, minutes count 5 → 15
- 19:10 | "Planning the edit myself took another 15 minutes" | Row 2 with a `Me` chip
- 19:13 | "Creating the entire edit, the text, the lines, the graphs, the paintings, the illustrations... 60 minutes" | Row 3, and a thumbnail pops under it for each named scene type
- 19:18 | "revisions took 10 minutes, sound design and music took 15" | Rows 4 and 5 (72)
- 19:22 | "so altogether I uploaded a raw video, did 15 minutes of planning and in two hours Claude created this" | Three-row summary panel + finished reel (73)
- 19:28 | "next time it's going to take almost half the time" | Caption `Next time: *half* the time`
- 19:34 | "one big takeaway... you need to understand how good content is edited in 2026" | Face + title with *good content* + four samples
- 19:40 | "and learn how to do that using AI" | Claude Code icon + `Learn how to do that *using AI*`
- 19:44 | "in 2027 the editors who learned AI video editing are going to be so far ahead... way too late to catch up" | Two captions in turn (74)
- 19:55 | "with only 14 days left it's the best time to join" | 14-days page with pill button and cursor (75)
- 20:00 | "design fundamentals... editing psychology" | Two platform screenshots with captions
- 20:04 | "cinematic short films, minimal animations, SaaS motion design, talking head" | Title + four vertical samples, each brightening on its name
- 20:10 | "our masterclass teaches everything about AI video editing" | Course card + three tool icons
- 20:14 | "the skills and courses to edit Iman Gadzhi videos, Vox documentaries, short form" | 2x2 grid of sample cards, each with a labelled chip
- 20:20 | "how to make $2,000 a month... land high paying clients" | Testimonial wall with the blueprint card
- 20:26 | "you only have 14 more days... lifetime access for just $299" | Face left, price card right: $1,200 struck, $299, button
- 20:38 | "This includes all the AI modules and all the skills" | Line under the card with *AI modules* italic
- 20:42 | "the program closes forever... your last chance" | Face
- 20:50 | "The link is down below. I'll see you inside" | Course image + `The link is *down below*`

## 3b. Planning rules the speaker states himself (13:18–15:40)

He explains his own choices for the reel he edits. They are the same logic this video's editor follows, so use them as rules:

- **Announce on the face, describe with a visual.** "Whenever he announces a new type, we stay on his face. Whenever he describes it, we actually show it."
- **Open on the speaker with captions only**, so the viewer connects with the person before anything happens.
- **Come back to the face at each topic change**; the viewer "needs to see his face again".
- **Make the first visual a strong, moving one** (a graph climbing a step on each repeated word) because it hooks.
- **Sync motion to repeated words**: one step of the animation per "up".
- **Pick the scene type from what the sentence is about:** a number or trend → graph; a person → character callout; a concrete story or place → painting or b-roll; a physical action ("take it down to the studs") → b-roll so it is felt; a real object or personal history → object callout with real photos; a list of options → an illustration cycling through them; the big closing idea → line + text through the key words; the final line → a text-centric quote scene.
- **A long sentence can split:** face for the first half, visual for the second half.
- **Balance:** vary the scene types so no two neighbours are the same and the video flows.
- **Plan before building.** A document with the script on one side and 3 candidate designs per beat on the other; a human picks or writes a note. Without the plan "the animations won't come together".
- **First render is 60–70 %.** Review it and give numbered, timestamped notes (text design, rough cuts, texture strength, hold time, missing detail), then re-render.
- **Sound comes last**, after picture approval: music bed, clicks for text, highlighter sounds for graphs, whooshes for transitions.

## 4. Ratios worth copying

- In Chapter 1 (the densest part) a new visual event lands **every 2–4 seconds**; no page stays static for more than about 4 s without something being added or the camera moving.
- A principle of about 20–30 s of speech gets: 1 map return (1–2 s) + 1–2 example plays (3–6 s) + 1 build/annotation (8–12 s) + 0–1 face returns (3–5 s).
- Face-only stretches are short (3–10 s) inside explanations and longer (10–20 s) around opinions, warnings and transitions.
- About one sentence in five gets an on-face caption; captions are for the hook, questions, numbers, deadlines and the stakes.
