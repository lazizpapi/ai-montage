---
name: "sam-styling"
description: "The 'sam-styling' edit for talking-head education, tutorial and course videos (16:9): the speaker keeps handing the screen to clean, dark, minimal pages where every visual is a literal picture of the sentence being spoken and each part lands on the word that names it. One file with the whole method: how to turn any transcript into designs and motions (noun = object, verb = motion, sentence shape = layout), a library of about 75 said-to-shown moves, the kit (colours, type, components), frame timings, sound and a build recipe. Learned from education/1edu.mp4 and education/2edu.mp4. Use whenever the user says 'sam-styling', 'sam style', 'like the education video', or wants a tutorial or explainer talking-head video edited this way."
---

# sam-styling

One style, learned from two videos by the same creator (Joseph, "Ultimate Editors"): `D:/ai-montage/education/1edu.mp4` (22:05,
the newer one) and `education/2edu.mp4` (20:57). Both are 1920x1080, 30 fps, a talking head on a dark slatted-wall set who
teaches how he trained Claude on a reel style, with course pitches inside. Where the two videos disagreed on the look, this file
takes one answer (mostly the newer video's) so the kit is coherent; §12 lists what was left out.

References in brackets are times in the videos: `[1: 2:55]` is 1edu at 2:55, `[2: 1:36]` is 2edu. "Measured" means read from
pixels or audio samples; "approx" means judged by eye. Copy the **moves and rules**, never the reference's own content.

**The one rule:** the picture is the sentence made literal, and each part of it appears on the word that names it. Nothing is
decoration. If you cannot say which word a thing belongs to, remove it.

---

## 1. Method: from a transcript to a plan

Work from a word-timed transcript. For each sentence, read it three times:

1. **Nouns → objects (§2).** Every thing he names becomes the real object: the app's tile, the folder, the clip itself playing,
   the font's name set in that font. Never a generic icon when the real thing exists.
2. **Verbs → motions (§3).** What happens to those things is the animation, performed on the object, on that word.
3. **Shape → layout (§4).** List, negation, question, feeling, number, advice: the shape decides whether the speaker stays on
   screen, where things sit and what kind of page it is.

Write each beat as `time | word it lands on | object | motion | where`. One clause = one beat.

Example [1: 1:40]: "For me, I'm **choosing** the yellow **lamp**. Then you **extract** a bright version ... the **gold**." A cursor
clicks the Lamp swatch and it rises and grows (choose); a copy is dragged out of it into an empty slot and recolours to gold, with
its hex and name (extract).

Rules that hold across both videos:

- **Announce on the face, describe with a visual.** The speaker says it himself [2: 13:18]: when a new type is announced, stay on
  the face; when it is described, show it.
- **A visual lasts as long as its sentence.** When the sentence ends, the page leaves. 2 s for a one-phrase claim, up to 10 s for a
  described design, longer only for screen rebuilds.
- **Build inside the page, do not cut between pages**, while the sentence continues: clause 1 puts the object, clause 2 adds
  label A, clause 3 adds label B.
- **Show the example while naming the thing.** "Line and text animations" is said over a real line-and-text reel, not a title.
- **Prove, explain, prove.** The piece plays as-is, then the same piece is frozen and taken apart, then it plays again.
- **Return to the map.** A numbered list of N things is one picture that comes back for 1-2 s before each item, with that item lit.
- **Usage advice goes back to the face** ("these are great anytime your subject talks about..."), or the finished page simply holds
  [1: 5:18, 5:37, 5:57].
- **Transitional sentences stay as face plus caption**; they carry the viewer into the next scene [1: 16:52].
- **The first visual is strong and moving**, within about 2 s, and is the payoff of the hook made literal [1: 11:45 rule 5].
- **A topic word is on screen 100-300 ms before it is said**, never after [1: 11:45 rule 4].
- **Vary neighbours.** No two scenes of the same type in a row; return to the face between two takeovers about different things.
- **Quoted words are typed where they would really be typed** (prompt box, chat bubble, script card).
- **Money and time are always numbers**, large, on the thing where that number lives (price card, plan card, time list).

### When nothing in the tables fits

1. Say the sentence as "**[thing]** does [what] to **[thing]**". Draw the things; animate the verb.
2. Ask **where it lives**: a price on a price card, a prompt in a prompt box, a setting in its menu, a statistic in a chart, a scene
   in a timeline. Rebuild that place cleanly and put it there.
3. Ask **what changes** between the start and end of the sentence (empty → full, grey → colour, one → many, many → one, here →
   there, wrong → right). That change is the animation.
4. Give each clause one step on its stressed word. A step with no word is cut.
5. If it only makes sense as words (a claim, a stake, a question, a deadline), it is a caption with one emphasised phrase.
6. If it is about feelings, is an aside or a bridge, stay on the face.

## 2. Noun → object

| He names | Show | Seen at |
|---|---|---|
| an app or tool | its real app tile (rounded square) with the name under it; several tools = a row, one per name | 1: 0:06, 7:38; 2: 8:04 |
| a file, folder, document | file or folder icon with its name; in a chat, a blue file card; folders carry a counter ("7 / 10", "235 animations") | 1: 8:41, 11:35; 2: 10:12 |
| a skill, a model, "the AI's brain" | one dark tile with a brain glyph and the name as a blue label; the same tile returns every time it is mentioned | 1: 0:21, 11:50, 13:43; 2: 10:30 |
| a video, clip, "this style" | the video itself, playing, in a card with its true aspect ratio | everywhere |
| "videos like these" (many) | a wall of cards around the head, or a fan or carousel on the page | 1: 0:29, 2:38; 2: 3:52 |
| a person | their clip with a name pill ("Chris Williamson · Host") | 1: 13:54 |
| a colour | rounded swatch, hex inside, plain name under it; sampled from the footage with a magnifier loupe | 1: 1:32-1:55 |
| a font | the font's name **set in that font** | 1: 2:10; 2: 1:24 |
| a count, money, minutes | the number, large, blue, counting up to its value | 1: 11:33, 21:45; 2: 1:00, 19:04 |
| a date or deadline | the date in bold blue with a hand-drawn ellipse; a red countdown for "few days left" | 1: 0:41, 7:13, 21:08 |
| a price | price card: old price struck through in red, new price big and blue, the button with a cursor on it | 1: 21:54; 2: 7:34 |
| a principle, step, category | numbered chip ("#2 **Graphs and Numbers** Scenes") that becomes the page header | 1: 4:59, 8:37 |
| N abstract things ("four principles") | N identical numbered tiles in a row or map, each with a thumbnail and a label | 2: 1:10; 1: 0:13 |
| a part of a picture ("the lower half") | a translucent blue zone box, or dotted guide lines, over that part | 1: 2:50; 2: 4:18 |
| a phrase of a script | the script as grey text, that phrase selected (box with corner handles) and bold | 1: 2:55; 2: 1:36 |
| a prompt or message | the words typed in the prompt box or chat bubble | 1: 10:33; 2: 9:34 |
| a UI control | macro zoom on that control, cursor clicking it | 1: 8:47, 14:06 |
| an effect or layer ("paper texture") | a small chip (icon + name) that is dragged onto the card, and the effect appears | 2: 2:40, 5:04 |
| sound, music | waveform track; list of tracks with play buttons; icon tiles "Sound design" / "Music" | 1: 19:11-19:42 |
| a plan, a storyboard | a document with rows; or a timeline of scene cards over a ruler | 1: 15:14, 17:00; 2: 13:08 |
| a feeling | the word itself, big, beside the head | 1: 7:00 |

If the object is not available as an asset, rebuild it cleanly (UIs are redrawn, never raw screen recordings) or ask the user for
it. A generic stand-in is the last choice; say so when you use one.

## 3. Verb → motion

| He says | Motion | Seen at |
|---|---|---|
| choose, pick, "I'm going with" | cursor moves and clicks; the chosen item gets a blue outline and rises or grows; the others dim | 1: 1:40, 14:06, 19:41 |
| collect, download, "placed them in a folder" | items lift, stack and fly into a folder; empty slots fill; a counter runs | 1: 8:52, 11:33; 2: 10:44 |
| drag, drop, upload, attach | the cursor drags the icon into the target; it becomes an attachment chip | 1: 10:25; 2: 9:26 |
| type, write, "this is the prompt" | text types at speaking speed, in sync with the voice | 1: 10:33; 2: 9:34 |
| click enter, send, "and boom" | macro zoom on the button, click, white flash into what comes next | 1: 11:16, 14:41 |
| open, double-click, "what's inside" | a window grows out of the icon and shows its rows | 1: 11:59; 2: 10:12 |
| break down, analyse, "made up of" | the object splits into its parts (card → frames; design → palette, fonts, shapes) | 1: 11:22, 11:27 |
| combine, package, "come together" | parts fly to the centre and merge into one object, through a flash | 1: 6:33, 11:49 |
| extract, sample, pull | a loupe or cursor lifts a copy out of the source into a labelled slot | 1: 1:32, 1:43 |
| apply ("applies a paper texture") | the effect fades onto the object at the moment its label appears | 2: 2:12 |
| tint, change, turn into | the same object recolours or morphs in place; its label rewrites by letter scramble | 1: 1:51, 1:10 |
| place, put ("place it in the centre") | the selected item lifts, flies to exactly that place with motion blur, restyles on landing | 1: 3:01; 2: 1:36 |
| add ("you add a callout") | a ready-made component appears beside the scene and is dragged in | 1: 3:15 |
| notice, highlight ("all these had one thing in common") | matching items get a blue outline; everything else darkens | 1: 9:25; 2: 8:50 |
| scan, study, look through | a scan line or the machine's cursor sweeps the object; rows light as it passes | 1: 11:37 |
| track, keep centred | a dashed crop box with a target dot slides to follow the subject | 1: 14:55 |
| cut out, remove | the bad parts turn red, vanish, and the rest closes up; a duration chip counts down | 1: 14:48 |
| don't need, without | the thing appears, greys out and crumbles away | 1: 0:06 |
| screenshot, capture | a flash frame; a copy shrinks and flies to the board | 1: 9:03; 2: 8:28 |
| grow, "more and more", "every single one" | a counter races while a swarm of items multiplies | 1: 11:30 |
| go up, increase (repeated word) | one step of the animation per repetition of the word | 2: 13:18 |
| render, export, wait | a progress row fills; a status pill changes its text | 1: 18:58 |
| point at, "this here" | a handwritten label with a curved arrow drawn to the spot | 1: 2:06; 2: 1:24 |
| "or", "another way" | the next variant slides in beside the first; earlier ones shrink to make room | 1: 5:30; 2: 3:28 |
| feeds, "uses all of that" | dotted lines with travelling dots from the sources into the target | 1: 12:30 |
| "again and again", "for each one" | the same move replays faster and faster, then a zoom-out on the total | 1: 9:08; 2: 9:00 |
| "take a look", "it says this", "here's the result" | the clip comes forward and plays with its own sound; the speaker stops | 1: 15:40, 19:49 |

## 4. Sentence shape → layout

| Shape | What to do | Seen at |
|---|---|---|
| Announcing a chapter or item | the map with that item lit and its title, 2-4 s; then 2-4 s of face | 1: 2:34; 2: 1:18 |
| Definition, how it is built | page: the example plus one handwritten label and arrow per property, on its word | 1: 2:47-3:23; 2: 2:12 |
| Variants ("you can..., or...") | one card per variant, added side by side | 1: 5:27; 2: 3:28 |
| Usage advice, opinion, aside, bridge | face, clean; or hold the finished page | 1: 5:18, 3:39 |
| Negation ("you don't need X") | X appears by the head, greys, crumbles | 1: 0:06; 2: 0:04 |
| "All you need is..." | one card low centre on the face | 1: 0:11; 2: 0:08 |
| Roadmap ("first..., then..., finally...") | one miniature scene per part, each the real thing that chapter contains | 1: 0:13; 2: 0:14 |
| Process in steps | numbered step chip as header; the action replayed below | 1: 8:37 |
| What the machine does | its work view: status line, its own tagged cursor, objects transforming | 1: 11:21, 17:54; 2: 16:04 |
| Reading a prompt aloud | typed in sync; key phrases boxed; a side list shows its structure | 1: 10:33; 2: 9:34 |
| Three abstract nouns | three small tiles or labels in a row over the chest, one per word | 1: 6:49; 2: 6:20 |
| Named list ("X, Y and Z") | one tile or card per name in a row, each on its name | 1: 7:21; 2: 6:50 |
| Condition → consequence | left-to-right diagram: cause → connector → tool → many of the consequence; the sentence as subtitle under it | 1: 6:43 |
| Before/after, bad vs good | side by side: bad on the left labelled plainly, arrow, good on the right | 2: 8:00, 7:02 |
| The viewer's question | face, punched in and dimmed, the question as a two-line caption | 1: 12:54; 2: 6:06 |
| Feeling | one big word each side of the head, on the word | 1: 7:00 |
| Deadline, urgency | caption with the time phrase in blue and a hand-drawn ellipse | 1: 7:13; 2: 7:27 |
| Stakes, prediction | caption pages on the face, the hard phrase in blue | 1: 21:01; 2: 19:42 |
| Proof number | huge blue counter over blurred testimonial screenshots | 1: 21:45; 2: 7:08 |
| Recap | every item back in one frame; then they merge into the result | 1: 6:20, 6:29; 2: 5:48 |
| "Here is the result" | flash; the piece plays alone, full length, no graphics | 1: 19:49; 2: 17:56 |
| Call to action | caption with the product name in blue; price card; a "link is down below" pill | 1: 22:02; 2: 7:42 |

### The five screen states

1. **Face, clean.** Announcements, advice, opinions, bridges, anything said *to* the viewer. Median 3 s, longest 15 s.
2. **Face + overlay.** The sentence is about the viewer or speaker and names one or two things. Things sit beside the head or low
   over the chest, never on the face. For a list that builds, punch in and put the speaker in the left half, list on the right
   [1: 12:35, 14:12]. For a short explanation with gestures, split the screen in half [2: 5:22].
3. **Dark page (takeover).** Anything that has to be looked at: an example, a UI, a diagram, a process. The voice keeps running.
4. **Light page (takeover).** The product being sold and what is inside it. The change of background alone says "this is the
   offer" [1: 7:17, 12:59, 21:08].
5. **Clip alone, with its own sound.** "It says this", "here's the result".

## 5. Move library

Design and motion for each kind of sentence. Use the nearest one; adapt the nouns.

### Opening, roadmap, chapters

| He says | Design | Motion | Seen at |
|---|---|---|---|
| "I'll show you how I made **this**" | the finished pieces first: a fan of 3 playing cards, centre one larger | flash or cut from the face in the first 2 s; hold 4-5 s | 1: 0:01; 2: 0:00 |
| "you don't need X, you don't need to know Y" | X's tile left of the head, Y's tiles right, each with a label | pop on the name → grey on "don't" → crumble | 1: 0:06 |
| "all you need is Z" | lower-third card: tile, name with the plan in blue, grey sub-line, small chip | punch-in; card rises with blur | 1: 0:11 |
| roadmap | per part, a miniature of what the chapter contains (the map; a prompt box with chips; the skill tile turning into result cards) | one camera move through all three, or one page each ~4 s; each sub-item on its word | 1: 0:13-0:28; 2: 0:14-0:32 |
| "it boils down to N principles" | row or map of N numbered tiles, all dim | tiles appear left to right | 2: 1:10 |
| "the kth principle is ..." | camera on tile k: thumbnail, number badge, title | slide to k, it lights, neighbours dim and blur; the label scrambles from "Principle k" to the title | 2: 1:18; 1: 1:10 |
| a sub-category or step | chip "#1 **Two Object** Alignments" over a blurred fan of examples | chip in the centre ~1 s → rises to the header → examples resolve | 1: 4:58, 8:37 |
| "edits like these" | wall of small cards at several depths around the head | fade in over 1 s, drift | 1: 0:29; 2: 3:52 |
| recap of a chapter | one board: every category with its chip, two cards and tiny notes | builds left to right, slow push-in, 8 s | 1: 6:20 |
| "these N things all come together" | the N markers around the head, labelled on their words | pop per item → fly to centre → merge → flash → the result | 1: 6:29; 2: 5:48 |

### Explaining how something looks or is made

| He says | Design | Motion | Seen at |
|---|---|---|---|
| properties of an example ("rough texture, dark edges, cinematic text in the middle") | 1-3 real examples; one handwritten label + curved arrow per property | one label per phrase; the property is applied live; whole set swaps by blur-slide for the next variant | 1: 3:55-4:43; 2: 2:12 |
| "a sans font like A or B; for special words a serif or a bolder sans" | one example; a generic handwritten label with an arrow to the text it means | arrow → label → the label scrambles into the font names set in those fonts | 1: 2:04; 2: 1:24 |
| a spec ("weight 300 to 400") | the spec as a handwritten note with an arrow to the exact text | one note per phrase | 1: 2:21 |
| "what colours can I see? the shirt, the lamp, the window" | the footage as a card; a loupe on each named thing with a hex chip | card zooms in; loupe pops per noun; colours drop into a swatch row | 1: 1:22-1:38 |
| "pick one, extract a bright and a dark version, tint a white and a black" | chosen swatch on top, four empty slots below | click → rise; a copy dragged per phrase, recolours; white/black appear then tint | 1: 1:38-1:55 |
| "the character in the upper half, the lower half for the hook text" | empty phone card; the clip drops in | drop → snap to the half → blue zone on the other half → two labels | 1: 2:44 |
| "find the most important phrase, put it big in the centre, the rest around it" | the piece on one side, the script on the other in grey | select (box or highlight) → goes bold → flies into the piece → lands big; then the rest flies in small | 1: 2:55, 3:28; 2: 1:36 |
| "add a callout with his name and position" | the component beside the piece; then alternatives | dragged in; a label per part; three variants fan in | 1: 3:15 |
| a build recipe ("start with a paper background, draw a line, place text across it") | empty card(s) built step by step exactly as told; effect and layer chips fly in | one step per phrase; two variants can build in parallel | 2: 3:06, 2:40, 5:04 |
| "splits the script and finds b-roll that shows it" | columns: script line above, matching clip below, the keyword on the clip | one column per line; arrow from the word to the clip | 2: 2:02-2:12 |
| "if you don't know good edits, you'll use AI to make more bad edits" | "Bad edit" card → dotted line → tool tile → three more bad cards; the sentence as subtitle below | diagram and subtitle build together, clause by clause | 1: 6:43 |
| "slop like this vs edits like these" | ugly card labelled plainly → arrow → good piece labelled | bad first, arrow draws, good appears | 2: 8:00 |
| describing a layout in words ("script on the right, empty boxes on the left") | a wireframe growing under the prompt | lines appear on "right", boxes outline on "left" | 1: 15:14 |

### A process on a screen (the person doing things)

| He says | Design | Motion | Seen at |
|---|---|---|---|
| "I head into (app)" | the app tile alone, then its window | pop, cursor clicks, window grows out | 1: 8:58, 14:04; 2: 8:04 |
| "I found this account, selected the 10 best" | the profile rebuilt; numbered badges on the picks | macro on Follow, click; scroll; badges 1-10; cards fly to the folder | 1: 8:44; 2: 8:04 |
| "collect at least 10 references" | folder centre, 5 + 5 dashed empty slots, "0 / 10" | slots draw; later fill as the counter runs | 1: 8:37-8:55 |
| "every good scene, screenshot it and drag it to the board" | player left, empty canvas right | flash → copy flies over; repeats faster; canvas fills and takes the frame; zoom out on the total | 1: 9:00-9:18; 2: 8:28-8:46 |
| "I noticed these were all X, so I grouped them and broke one down" | the board; matches outlined, rest dark; a new titled panel | outline → gather → cursor drags a panel, title types → items fly in → one enlarges and gets labels | 1: 9:23-9:56; 2: 8:50 |
| "so now we have A and B" (inventory) | two icon tiles low over the chest, or windows collapsing into two icons | each on its word; they become the inputs of the next scene | 1: 10:17; 2: 9:22 |
| "drop them into Claude" | rebuilt prompt box; icons dragged in become chips | drag, snap | 1: 10:25; 2: 9:26 |
| reading the prompt | typed in the box in sync; window grows; camera pushes in on the last lines; the deliverables get selection boxes | when he lists "three things", the box moves left and a numbered list builds at the right, sub-items as small tiles | 1: 10:33-11:16; 2: 9:34 |
| instructions in a prompt ("first..., then..., then...") | checklist rows beside the prompt, key word bold | one row per instruction | 1: 14:20 |
| "set the model, set the effort" | macro on the control; its menu | open, cursor picks, the chip updates | 1: 14:06; 2: 11:54 |
| walking through a document | the real document, one section in view, a blue focus outline; the picked option outlined | scroll and push-in per paragraph; cut to the face for commentary between sections | 2: 13:08; 1: 15:32 |
| "for this line I planned ..." | the plan row: the clip, the typed plan, a hand-drawn sketch of the idea | clip plays 3-5 s with its sound → text types → one sketch element per spoken element | 1: 15:40-16:55 |
| "here's a macro view" | storyboard timeline: scene cards over a ruler, script line under each, a pill naming the scene type, dashed "+" for what is next | scrolls; placeholders fill as named; ends zoomed out with a legend | 1: 17:00 |
| revision notes | numbered notes typing on one side; the piece paused with a blue box on the problem, a timestamp label, a scrub bar | one note = one timestamp | 2: 17:04 |
| "an audit: what happens, when, which sound" | a table; the column he names lights up | rows fill | 1: 19:23 |
| "adds the sound effects at the right time" | multitrack timeline: video thumbnails, SFX, voice waveform | ticks appear along the SFX track under a sweeping playhead | 1: 19:30 |
| "picks 10 soundtracks, I choose one" | grid of track rows with play buttons | cursor plays a few; the chosen row gets an outline; a music track joins the timeline | 1: 19:34 |

### The machine working

| He says | Design | Motion | Seen at |
|---|---|---|---|
| "it takes the videos, breaks them down frame by frame, transcribes" | work view with a status line; a stack of cards | deals out into a row → each explodes into a column of frames → text types under them | 1: 11:21; 2: 10:04 |
| "pulls the palette, the fonts, the shapes, the proportions" | one still in the centre; a labelled group per noun around it | swatches, font samples, outlines, dimension lines, each on its word | 1: 11:25 |
| "does this for every animation ... 235" | a swarm of cards multiplying with a racing counter | sucked into a folder; the number lands | 1: 11:30; 2: 10:44 |
| "scans the board and writes a rule book" | scan line over the board; a document window | sweep, rows light; title then numbered rules type | 1: 11:37 |
| "packages it into a skill called ..." | the parts merge into the skill tile with its blue name | merge → flash → tile; afterwards the tile sits small over the chest | 1: 11:49; 2: 10:30 |
| "what's inside it?" | the tile → a window with rows; each row opens to its real contents | question as a caption; double-click; one row lit, the others blurred | 1: 11:53-12:30 |
| "the skill uses all of that" | dotted lines with travelling dots from the other rows into it; an arrow out to a result | lines draw, dots run | 1: 12:30 |
| "transcribes, cuts the silences, crops and tracks" | the clip with a word-timed transcript and pause chips; a waveform; a tracking crop box | chips turn red and vanish, duration counts down; the box follows the face across cuts | 1: 14:42-15:02; 2: 12:20 |
| "builds scene A, then scene B ..." | chat log or self-ticking checklist on one side; the finished scene playing on the other | entry and scene together, per sentence | 1: 18:23; 2: 16:04 |
| "in about 45 minutes ... the final render" | big blue duration over a mini timeline; a progress row | number in; bar fills | 1: 18:53 |

### With the speaker on screen

| He says | Design | Motion | Seen at |
|---|---|---|---|
| "design, psychology and stunning scenes" | three small labels or icon tiles in a row over the chest | one per word | 1: 6:49; 2: 6:20, 10:38 |
| "confused or overwhelmed" | one big word left of the head (white), one right and lower (blue) | blur-in on each word; slow drift | 1: 7:00 |
| "do I need to do this every single time?" | two-line caption, the key phrase blue; face punched in and dimmed | word by word | 1: 12:54; 2: 6:06 |
| "not only A, also B, C and D, but E" | speaker left; three-item list right, icon + bold line + grey sub-line | each on its clause; earlier items dim; the list is then replaced by result cards | 1: 12:35 |
| "take a raw video and edit it in this style" | raw thumbnail, skill tile, result card, left to right over the chest | left on "raw", right on "this style" | 1: 13:43 |
| "this clip is horizontal and has silences" | speaker left; the clip at right with a dashed 9:16 box; a waveform with red gaps | box on "horizontal", waveform on "silences" | 1: 14:12 |
| "here's the first draft" | the piece beside the face with a small label above it | face blurs briefly as it lands; it plays | 2: 16:48 |
| "it's A, it's B, it's C" (adjectives) | example card on one side; a bullet per adjective | each on its adjective; earlier ones stay | 2: 0:56 |
| "$100 per video ... $3,000 a month" | a wall of pieces and a big number | counts as he says it | 2: 1:00 |
| "the only cost is the plan" | two plan cards, his outlined in blue with a small chip | cards rise; outline draws | 2: 18:58 |
| "cuts 15 minutes, planning 15, building 60 ..." | a list beside the face: icon, label, thin progress line, minutes | row per item; minutes count up; line fills | 2: 19:04 |

### The offer (light page) and the close

| He says | Design | Motion | Seen at |
|---|---|---|---|
| "this is why we built (product)" | product card alone; the sentence as a subtitle, the name blue | blur-push in | 1: 7:04 |
| "five masterclasses: A, B, C, D, E" | headline with the number and noun bold; a row of course cards; a sample under each | row slides in staggered; headline types; one sample per name; pan along the row | 1: 7:17, 21:13; 2: 6:50 |
| "walks you through the tools X, Y, Z, from A to Z" | course card; a tile per tool; "From **A to Z**"; small grey reassurance line | card shrinks up; tiles pop per name | 1: 7:35; 2: 7:16 |
| "the fundamentals and the psychology" | two lesson screenshots with headers, first word bold | second on its word | 1: 7:29; 2: 6:58 |
| "we've helped editors make a total of ..." | huge blue counter, a line above and below; testimonial posts blurred around | counts 2.5 s | 1: 21:45; 2: 7:08 |
| "this one is not included" | caption with "not" in red | word by word | 1: 13:07 |
| "closes on (date) ... lifetime access for $299" | caption with the date; then a dark glass price card beside the face, "Includes ..." under it | strike draws on the old price; new price swaps in on the number; cursor on the button | 1: 21:50; 2: 7:34 |
| "the link is down below" | caption with the product name blue + a small pill with an arrow | fade in; exit by blur | 1: 22:02; 2: 20:50 |
| "and this is the final result" | flash; the piece alone, centred, on black lit by a blurred copy of its own colours | plays in full (about a minute), no commentary | 1: 19:49; 2: 17:56 |

## 6. Shape of a whole video

| Part | Length | What happens |
|---|---|---|
| Cold open | 0-6 s | one line on the face, then the finished result |
| Hook | 6-13 s | what you do not need (crumble), the one thing you need (card) |
| Roadmap | 13-30 s | three miniatures, one per chapter |
| Promise and first mention of the offer | 30-47 s | wall of examples; product card; deadline page |
| Chapter 1: the idea taken apart | 5-6 min | the map; per item: marker, example, annotations, advice on the face; recap board; "why this matters" diagram |
| Pitch 1 | about 1.5 min, a third of the way in | light pages: courses, tools, contents, a deadline caption, the call to action |
| Chapter 2: the process | 4-5 min | numbered steps replayed as rebuilt screens; the prompt typed; the machine's work view; what the result contains |
| Pitch 2 | under 1 min | what is and is not included, deadline |
| Chapter 3: doing it | 5-6 min | settings, prompt and checklist, the job on the clip, the plan with sketches, the storyboard, the build log, sound |
| The result | about 1 min | plays alone |
| Close | 1-1.5 min | time and cost; the takeaway as captions; final offer on light pages; proof counter; price card; link |

Pace, measured on 1edu: 249 separate visual events in 22 minutes, **one every 5.3 s**. In explanations something new lands every
2-4 s. The clean face is about 17 % of the running time (56 runs, median 3.2 s, longest 15.5 s); the speaker is visible for
longer than that because shots with overlays are not counted. About one sentence in five gets a caption on the face.

## 7. The kit

### Colours

| Token | Value | Use |
|---|---|---|
| Dark page, top | `#010109` near-black, slightly blue (measured) | upper half of every dark page |
| Dark page, bottom | `#1d1e23` to `#292a2f` (measured) | bottom edge |
| Streaks | faint vertical light lines 50-90 px apart, rising from the bottom edge; about 22/255 at the bottom, gone above mid-height (measured) | all dark pages; they echo the slatted wall and never move |
| Dark UI | fill `#1c1d22`, chips `#34353a`, glass card `#252426` (measured) | prompt box, windows, price card |
| Accent blue | `#5eb7f4` text, `#3fb1fc` buttons (measured); a deeper blue, approx `#2b8fe8`, on light pages | emphasised words, skill names, counters, outline of the active item, the button |
| Text | white on dark, near-black on light; secondary text at 55-65 % | |
| Light page | `#f7f5f3` with a barely visible grid of 256 px cells; pale-blue halo `#dfe7ec` behind a centred object (measured) | the offer only |
| Result page | black with a blurred copy of the playing piece as ambient light | the result |
| Red | the word "not", the strike on an old price, silent gaps, "bad" cards, a countdown | warnings and removal only |
| Brand colours | only on the brand's own tile or artwork | |

One accent colour. No gradients except the bottom of the dark page, the halo, and the ambient light of the result page.

### Type

- **One geometric sans** for everything (approx: Outfit or Urbanist; the reference's font was not identified). Running text thin,
  about weight 300. **Emphasis is the same family at 600-700, usually blue.** One emphasised phrase per line.
- **Handwriting** (approx: a thin marker script like Caveat), white on dark, blue-grey on light, for annotations only.
- Sizes at 1080p: caption 52-56 px (measured); the big feeling words about 130 px (measured); page headers and chips about 30 px,
  labels under tiles 18-22 px (approx).
- Check that both fonts have the Uzbek ʻ (U+02BB) before rendering.

### Captions on the face

One line, centred as a whole, vertical centre at 85-86 % of the frame height; two lines when the sentence is long. Words appear
one by one in pre-laid-out positions, so the line never re-centres as it grows. No plate; the lower part of the picture is
darkened and softened a little while a caption is up. Captions are for the hook, questions, numbers, deadlines, stakes and the call
to action, not continuous subtitles. A time phrase gets a hand-drawn blue ellipse.

### Components

- **Card:** the picture with rounded corners inside a slightly larger translucent frame, lighter on its top edge. On light pages,
  a white card with a hairline border and a soft shadow instead.
- **Fan of 3**, **carousel row** (centre upright and bright, sides turned and dim), **wall** (many small cards at several depths,
  far ones blurred, drifting).
- **App tile + label.** **Skill tile** (dark, white brain glyph) + blue name.
- **Map of numbered tiles:** rounded squares with a thumbnail, a number badge and a label, joined by a dotted line. Active = lit
  and sharp; inactive = dim and blurred.
- **Number chip:** small dark tile "#2" + a title whose first words are bold. Step chips show the other step numbers as ghosts at
  the frame edges.
- **Prompt box:** "✳ What are we **training** today?" over a rounded dark box (the verb changes with the task); attachment chips
  (icon, name, type line); model chip; coral send button. **Chat view:** status line, growing rows, blue file cards. The machine's
  cursor carries a coral name tag; the person's cursor is plain white.
- **Handwritten note + curved arrow**, **selection box** (thin outline, four corner handles), **zone box**, **dotted guides**,
  **loupe + hex chip**, **swatch**, **effect chip**, **name pill**, **checklist row**, **progress row**, **folder + counter**,
  **storyboard timeline**, **multitrack timeline**, **table with a lit column**.
- **Price card:** dark glass; product name; old price grey with a red strike; new price big and blue; blue button.
- Rebuilt UIs show only the control that matters, with no real personal data.

## 8. Motion (30 fps; frame counts measured on 1edu, patterns confirmed on 2edu)

| Move | Timing |
|---|---|
| **Blur-push**, face → page (the default) | face blurs and darkens over 4-5 frames while drifting up; the page's content rises from below, blurred, and is sharp 8-12 frames later; 0.6-0.8 s in all |
| Page → face | the page blurs and lifts over 6-8 frames; the face comes out of blur over 10-14 |
| Focus pull | when a card lands beside the speaker, the face blurs for 3-5 frames and sharpens when the card is in place |
| **White flash** | bloom to white 12-14 frames, white 4-7, clear 12-14 onto a scene that arrives blurred. Only for: Enter pressed, parts merged, the result revealed (about ten in 22 minutes) |
| Hard cut | between face framings (wide ↔ punch-in of about 115-130 %) and for the shortest face inserts |
| Dip to black | once, to end the roadmap: 0.5 s out, 0.3 s black, 0.5 s in |
| Caption word | on its spoken word, 3-4 frame fade with a little blur |
| Caption ellipse | draws in 8-12 frames once its word has landed |
| Caption exit | the whole line blurs and fades in 8-10 frames, 0.2-0.5 s after the sentence ends |
| Big word by the head | 5-frame blur-in on the word |
| Arrow, then handwriting | arrow draws in 0.3-0.4 s; the label writes on left to right in 0.4-0.6 s |
| Letter scramble | 0.5-0.7 s, letters land in random order |
| Select → fly → land | box snaps on; 0.5 s flight with motion blur; restyles on landing |
| Pop (tile, card) | from about 80 % scale with blur, 6-8 frames, no visible overshoot; rows stagger 3-5 frames |
| Crumble | grey over about 10 frames, falls apart over about 15 |
| Chapter marker | 3.5-4 s: about 1 s of travel, the scramble, a hold |
| Number chip | centre about 1 s, then 0.4 s up to the header as the content rises |
| Counters | 2-3 s to the value |
| Typing | at the pace of the voice, never faster than he reads |
| Inserted clip | comes forward and plays 3-5 s with its own sound |
| Holds | a finished page keeps a slow push-in of a few percent for up to 8 s; nothing is ever fully frozen |

Everything eases out (fast start, long settle). Blur is both the transition and the "not in focus" state: whatever is not the
subject is blurred and 40-60 % darker.

## 9. Sound

Measured on 1edu from levels and spectrograms, not by ear. The voice is centred, median about -24 dBFS, peak -1.4. Of the 249
visual events, 190 (76 %) carry a stereo burst: a broadband **whoosh about 1 s long that swells into the change and peaks on it**,
around -26 dBFS (-20 on the two biggest flashes). A quiet stereo bed runs under the first eight minutes only. Clicks, typing and
pops could not be separated from speech. The speaker says sound is done last, from a table of time, what happens on screen, the
effect and its level, with clicks for text, whooshes for transitions and a music bed [1: 19:15; 2: 17:24].

For our renders: a soft wide whoosh on every page change and flash, peaking about 25 dB under the voice's peak; small clicks on
cursor clicks and typed text; nothing during continuous motion; the voice is never ducked.

## 10. Do and don't

Do:
- Make every visual the literal thing being said, on its word.
- Alternate face and pages; return to the face for advice and bridges.
- Use the real object, rebuilt cleanly. Let clips play.
- Keep to white, near-black and one blue; one emphasised phrase per line.
- Come back to the same map, tile and skill icon so the viewer always knows where they are.
- Keep the head clear: overlays go beside it or over the chest.
- Finish with the result playing alone, then the offer.

Don't:
- No decoration without a word behind it.
- No neon, no purple, no glow except the white flash and the blue label of a skill.
- No continuous subtitles, no caption plates.
- No emoji, clip-art or cartoon characters.
- No spin, glitch or bounce; no overshoot.
- No second accent colour or second emphasis style.
- No raw screen recordings and no real private data in rebuilt UIs.

## 11. Build recipe

1. Transcribe with word times (the workspace pipeline in `D:/ai-montage/CLAUDE.md`). Mark chapter starts, lists, names, numbers,
   quotes, questions, deadlines.
2. Go through the transcript with §1-§5 and write the plan: `time | word | state (§4) | object | motion`. Show it to the user
   before building; the speaker's own rule is that a human plans and the first render is only 60-70 % right.
3. List the assets the plan needs (logos, clips, screenshots, fonts) and ask for what is missing.
4. Build the kit once: dark page with streaks, light page with grid, card frame, blur helper, caption with pre-laid-out slots and
   ellipse, handwriting write-on and arrow, selection box, scramble, counter, typing, numbered map and chip, prompt box and chat
   view, cursor, price card, flash.
5. Render each frame as a pure function of time. Preview about 12 key moments as stills first; confirm one still of the look with
   the user when it is the first video in this style.
6. Sound last, from a table of time, event, effect and level. Mux with the untouched voice.
7. Check: head never covered; every element has its word; one emphasised phrase per line; no two neighbours of the same scene
   type; captions clear of the mouth.

### Worked examples (invented, to show the method)

- "Avval ChatGPT'ga savol berardim, endi esa Claude hammasini oʻzi qiladi." Before and after with two tools: face + overlay.
  ChatGPT tile left of the head on its name; it greys on "endi esa"; Claude tile right of the head on its name; a short checklist
  ticks itself under it on "oʻzi qiladi".
- "Men promptni yozaman, Enter bosaman va 30 soniyada tayyor video chiqadi." A process with a result and a number: dark page. The
  prompt types on "yozaman"; macro and click on "Enter"; flash; the clip plays in a card on "tayyor video", with a timer chip that
  ran to 0:30.
- "Bir oyda obunachilarim 2 mingdan 15 mingga oʻsdi." Growth of a number: a blue counter 2 000 → 15 000 over a line that climbs as
  it counts, with the channel's avatar and name beside it so the number has an owner.
- "Koʻpchilik shu yerda xato qiladi." A bridge: face, punched in, nothing else; at most a caption with "shu yerda" emphasised.

## 12. Sources, and what is not in this file

- Left out on purpose, to keep one coherent kit: 2edu's slate-blue page with a square grid; its blue **italic serif** accent word
  and "Chapter One" serif lower-third; 1edu's glowing glass cubes as chapter markers (replaced here by the numbered map, which both
  videos use in some form). Say so if the user asks for any of them back.
- Not known: the exact fonts; the names of individual sound effects; whether the quiet bed is music.
- 1edu was read at 1 frame per second over its whole length plus 30 strips at 30 fps; 2edu at 1 frame per 2-4 s plus stills.
  Times outside the frame-measured moves are good to about ±0.5 s.
- Full beat logs (every sentence of both videos next to what is on screen), the measurements and the analysis tools are archived in
  `D:/ai-montage/_work/samref/` (`skill_refs_archive/`, `words.txt`, `sheets/`, `strips/`). They are not needed to use the skill.

## Changelog

- 2026-11-12: first version from 2edu.mp4; said-to-shown method and beat log added.
- 2026-11-12: 1edu.mp4 analysed in full; idea dictionary and measured kit added.
- 2026-11-12: everything merged into this single file at the user's request; one kit chosen where the two videos differed; the
  separate reference files moved to `_work/samref/skill_refs_archive/`.
