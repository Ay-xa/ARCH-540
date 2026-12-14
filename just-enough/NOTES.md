# Just Enough presentation page: notes

Written 2026-12-14. This file records where every image and every number on `index.html` came from, so the page can be checked and corrected. Paths are relative to the working repository root unless they start with `just-enough/`.

## Files

| File | What it is |
|---|---|
| `just-enough/index.html` | The page. One file, CSS and JS inline. One web-font link (Source Serif 4, Google Fonts); falls back to Georgia. |
| `just-enough/img/` | 17 images, about 4.3 MB together. |
| `just-enough/media/demo.mp4` | Not there yet. When the file is added, the Demo section shows the video instead of the poster. Nothing else needs changing. |

To edit the author line: search `index.html` for `AUTHOR LINE: confirm`. The name, affiliation and email are written only there; the credits and the footer copy them with a small script.

## Images

All tool screenshots were captured on 2026-12-14 from the public copy of the tool (`Assignment_2/02_Prototypes/Version_03/tool/index.html`, English, Demo Mode) at 1440 × 900, saved as JPEG quality 80. "Beat" = chapter, step inside the tool's demo.

| Image | Source |
|---|---|
| `a1-site.jpg` (also the video poster and social image) | Tool, entry A, beat 0,0 (opening) |
| `a2-wind.jpg` | Tool, entry A, beat 2,0 (eight wind directions) |
| `a2-works.jpg` | Tool, entry A, beat 3,4 (calm and sunny ground overlap) |
| `a3-gap.jpg` | Tool, entry A, beat 5,1 (mean PET against range) |
| `a4-first-walls.jpg` | Tool, entry A, beat 6,2 (first walls, counted) |
| `a4-why.jpg` | Tool, entry A, beat 7,0 (low sun and wind from the same side) |
| `a5-advice.jpg` | Tool, entry A, beat 8,1 (round-two advice) |
| `a5-revised.jpg` | Tool, entry A, beat 9,1 (revised scheme, counted) |
| `a6-enough.jpg` | Tool, entry A, beat 10,3 (verdicts, stop) |
| `a6-handoff.jpg` | Tool, entry A, beat 11,1 (starting brief) |
| `b1-orientation.jpg` | Tool, entry B, beat 12,1 (orientation by sun) |
| `b2-roof.jpg` | Tool, entry B, beat 12,2 (roof opens) |
| `b2-glass.jpg` | Tool, entry B, beat 12,5 (west wind, glass closes) |
| `b3-advice.jpg` | Tool, entry B, beat 12,6 (advice b1, b2) |
| `b3-live.jpg` | Tool, entry B, beat 12,9 (operable pavilion panel) |
| `s-start.jpg` | Tool start page, cropped to the content |
| `pet-inputs.svg (recoloured from the vector file PET_Inputs_To_Output.svg; numbers unchanged)` | `Assignment_2/04_Presentation/PET_Diagram/PET_Inputs_To_Output.png`, resized to 1500 px wide, 64 colours. The author's own computed diagram. |
| Entry A and entry B line drawings (inline SVG) | `Assignment_2/02_Prototypes/Version_03/tool/entry_a.svg`, `entry_b.svg`, copied unchanged except for an added text label |
| Five-stage drawing in the hero (inline SVG) | Drawn for this page. Stage definitions from `ARCH540_Tool_Abstract.md`, English section 2. |
| Six-step diagram | Drawn for this page in HTML. Step names from `TOOL_LOGIC_FRAMEWORK_2026-12-14.md` section 06; who does each step from the tool's own step labels. |

No image comes from a precedents folder, and no photograph is used.

## Facts and numbers

Short names: **TOOL** = text shown on the tool's own screens (read from the running tool on 2026-12-14). **INV** = `Assignment_2/02_Prototypes/Version_03/P3_INVENTORY_2026-12-14.md`. **HANDOFF** = `Assignment_2/02_Prototypes/Version_03/FULL_MODE_HANDOFF.md`. **FRAME** = `Assignment_2/02_Prototypes/Version_03/TOOL_LOGIC_FRAMEWORK_2026-12-14.md`. **ABS** = `Assignment_2/04_Presentation/ARCH540_Tool_Abstract.md`. **SCRIPT** = `ARCH540_Tool_Talk_Script.md`, **OUTLINE** = `ARCH540_Tool_Talk_Outline.md` (same folder). **RS** = `Assignment_2/01_Research/Research_Strategy.md`.

### Hero and idea

| On the page | Source |
|---|---|
| Demo site Emery Barnes Park; winter, December to February, midday, 360 hours; PET | task brief; TOOL; INV section 0 |
| Five stages and their definitions | ABS English section 2 |
| "For half the year in Vancouver, rain and cold thin out public life", two states, same setting for walking, standing, sitting | ABS English section 1 |
| Nearly 60 % of Vancouver's carbon pollution from natural gas for space and water heating | SCRIPT K3; OUTLINE source S3 (City of Vancouver, Shape Your City: Home Heating and Cooling, 2022; page gives no data year) |
| 38 % dissatisfied against a target of 20 %, US office buildings | SCRIPT K4; OUTLINE source S5 (Parkinson et al. 2021) |
| Thesis statement (quoted) | RS section 1, author's wording of 2026-11-25 |
| "Just enough" cuts both ways; vigorous activity may need shade and moving air; comparison with a cold air-conditioned room | RS section 1, 2026-11-29 note |
| The tool demonstrates and gives evidence of direction; it does not prove | RS, 2026-12-03 update |

### How it works

| On the page | Source |
|---|---|
| Two entries and their flow lines | FRAME section 03; TOOL entry page |
| Six steps READ to VERIFY | FRAME section 06 |
| Who does each step (designer / computation / computation + AI / AI + strategy library / designer / computation + designer) | TOOL step labels |
| AI as interpretation layer; advice is a hypothesis; stop when needs are met | FRAME section 07 |
| Wind = airport wind slowed by the city and by walls; airport wind measured at 10 m | ABS section 5; HANDOFF 4.1 |
| "A PET of 5 °C feels like being in a room at 5 °C" | ABS section 5 |
| Strategy order: use what the site offers, move the activity, local passive protection, more enclosure | TOOL advice panel |
| Advice anatomy (wall blocks 27 % of sun, covers 3 % for wind; trade-off; verify; `WALL yoga SE = none`) | TOOL, entry A beat 8,0 (advice d1) |
| Status words hypothesis / tested / untested / uncertain / designer decides | TOOL advice tags |

### Entry A (all from TOOL, entry A, unless noted)

| On the page | Beat |
|---|---|
| Four activities, 1.0 / 3.3 / 4.0 / 4.8 met | 1,0 |
| East wind 111 h, west wind 67 h of 360 | 2,0; INV section 0 |
| Wind reaches the park from two sides: north to north-east, south-west | 3,0 |
| Noon sun 17° high; sun in 53 % of hours against 7 % | 3,2 |
| "Already works" ground is 8 % of the park; 30 % cut-offs are display settings | 3,3 and 3,4 |
| Strategies 1 and 2: use the calm sunny ground, group back to back | 4,0 and 4,1 |
| Open air, 360 h: 72, 62, 57, 3 % of hours within range | 4,2 |
| Nearly every hour out of range is too cold; sitting about 9 °C below its range | 5,0 and 5,1 |
| Trial rule: the further out of range, the more protection | 6,0 |
| First walls: market +22 to 79 %; yoga 65 % (−1); yoga sun 36 → 21 % | 6,2 and 7,0 |
| Solid wall in the path of the low sun; wind arrives turned | 7,0 and 7,1 |
| Seven pieces of advice; four in the revised scheme | 8,0 to 9,0 |
| Revised: yoga 92 %, market 91 %; aerobics too warm 3 → 9 % | 9,1 and 9,2 |
| "Too much protection is also a failure" | 9,3 |
| Openable neighbour glass; too-warm 14 → 6 %; walls fully open 43 % of hours | 10,1 and 10,2 |
| About nine hours in ten; 94, 95, 91 %; reading room uncertain | 10,2 and 10,3 |
| Starting brief: glass toward the low sun, solid wall and roof to north-east, open to south, walls that move | 11,1 |
| 178 east-wind and west-wind hours used where fixed walls are involved | TOOL basis lines; INV section 0 |

### Entry B (all from TOOL, entry B, chapter 12, unless noted)

| On the page | Beat |
|---|---|
| Walls stay, roof and glass move; two enclosed rooms not computed | 0 |
| At most 21 % of 360 hours have direct sun; eleven orientations, 5.4 to 12.8 %; 195° highest; geometry check for an earlier pavilion version | 1; INV section 4; HANDOFF section 5 |
| Roof stays closed for aerobics: too-warm 6 → 15 %; rain is a design rule | 3 |
| East wind 111 h glass opens; west wind 67 h glass closes; market 74 / 80 / 84 % | 4 and 5 |
| Advice: yoga 95.8 % (open air 59.7), aerobics 94.2 % (76.1), market 84.0 % (55.7) | 6 and 7 |
| Glass normally closed; roof left to the designer; sitting and reading uncertain; six items | 7 and 8 |
| The pavilion panel is the one freely operated part | 9; INV section 2 |

### Status, Full Mode, method, credits

| On the page | Source |
|---|---|
| What works / placeholders / fixed demo activities | HANDOFF section 1 and section 5 |
| Twelve activities; four with park results, twelve with pavilion results | HANDOFF section 1; INV section 6 |
| Advice written once on 2026-12-09 by a separate Claude session given only the rule base and one evidence pack, saved unedited | HANDOFF 4.3; INV section 3a |
| 2D wind: walls endlessly tall, no roof, shelter overestimated, no run met its target, read as direction and upper bound | HANDOFF sections 5 and 6; INV A.3 |
| Opening the roof cannot change the wind in the results | HANDOFF section 5 |
| Sitting and reading uncertain because indoor air is taken as outdoor air | HANDOFF section 5 |
| Pavilion position and 195° are a trial placement | INV section 4; FRAME part 2 |
| What Full Mode would add (compute program, custom activity, import, live advice, wind source) | HANDOFF sections 3, 4 and 7 |
| Weather file CWEC 2020, Vancouver International Airport; December to February, 12:00 to 16:00, 360 hours | HANDOFF section 3; ABS section 4 |
| Air temperature mean 6.3 °C, min 0.7, max 13.8 over the 360 hours | INV section 3a (`emery_demo.json`, period) |
| 2009 building outlines from City of Vancouver open data; paths from OpenStreetMap; trees from the City's public tree data | `Assignment_2/01_Research/Site_Wind/README.md` (lines on building-footprints-2009 and `emery_existing.json`) |
| Trees not counted in wind or shade | TOOL basis lines |
| PET with the Ladybug Tools comfort library | HANDOFF section 3 |
| Ranges 11–21 °C (Cambridge, Sheffield; Pantavou 2018; read from plot, ±1 °C) and 10–18 °C (Glasgow; Krüger 2017); no local PET study | ABS section 6 and its source table; INV section 6 |
| Activity table: met, clo, range, label | TOOL program input page (entry A, A2); INV section 6 |
| PET diagram numbers (16.4, 10.3, 9.6, 6.9, 4, 0.8 °C; wind × 0.3 is illustrative) | `Assignment_2/04_Presentation/PET_Diagram/README.md` and the figure itself |
| Limits list | HANDOFF section 5; ABS section 9; TOOL basis lines; Site_Wind README ("not checked against another method") |
| Rhino for the pavilion model | HANDOFF 4.2 |
| OpenFOAM for the 2D estimate; coarse 3D site model through Eddy3D | HANDOFF 4.1; Site_Wind README (first section) |
| three.js | the tool's source (`three@0.160.0`) |

## Left out on purpose

- The 26 % figure for global building-operation emissions (in SCRIPT K2): kept the page short and local.
- "Activity intensity matters about 21 °C more than enclosure" (ABS section 8): the abstract itself says this came from an older test box and should be recomputed.
- Error bands of 2 / 1 / 0.5 °C and the three-state verdict of the older prototype (ABS section 6): not part of the current tool's screens.
- Mean airport wind speed, per-wall percentages and most evidence ids: too detailed for a first reading.
- The older research figures in `Site_Wind/figures` and `Pavilion_Check/figures`: several carry earlier activity names or earlier comfort ranges, or are in Chinese, so tool screenshots were used instead.
- Precedent projects named in SCRIPT part 4: no images of other firms' work, and the text was not needed.
- The other three sites that have wind and sun results (INV section 3c): they are not in the demo.

## For the author to confirm

1. The author line (name, degree, school, course, term, email).
2. The pavilion is described only as "a small pavilion with a movable roof and openable glass". The tool's own pavilion panel calls it a reconstruction study and names its source building; the page does not.
3. Range labels. The tool's program page labels the three demo ranges "set by the designer"; one caption inside the demo says "three are assumed". The page follows the program page.
4. "Protected" is defined as "a wall against the wind" (ABS). ABS notes that the older tool rule used a different definition.
5. The one-sentence statement ("How little building does a place need to be comfortable for what people do there?") and the section titles are new wording.
6. The credits say Claude was used "as a coding and writing assistant throughout". The text of this page was drafted with it as well, from the source files listed above.
7. The browser tab title of the tool still reads "Prototype 3 · UI mock". The page links to it as "the tool".

## Added 2026-12-14: tool-logic animation

- `tool-logic/index.html` is a copy of the author's own animated explanation (working repo: `Assignment_2/04_Presentation/Web_Intro/concepts/F_logic_check_neon/index.html`, version of 2026-12-09), unchanged. It is embedded in section 03 as a frame and linked for full-screen viewing. Its text and numbers are the author's and were not re-checked against the page.

## Changed 2026-12-14: no video; the evolution demonstration plays in the page

- The video slot and `media/` were removed. Section 02 now loads the author's own narrated demonstration (working repo: `Assignment_2/04_Presentation/Site_Demo/evolution_v4.html`, Chinese: `evolution_v4_zh.html`, both copied unchanged) in a frame when the visitor presses "Play the demonstration".
