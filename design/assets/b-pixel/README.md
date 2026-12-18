# Elf Line · Pixel Cabin

65 isolated RGBA PNGs. See _contact-sheet.png for the labelled QA grid. The game files have no captions. Only the title ribbon contains lettering.

| Directory | PNGs | Contents |
| --- | ---: | --- |
| room | 13 | Cabin surfaces, furnishings, fire and recipe states |
| line | 7 | Hopper, roller loop and end stop |
| stations | 17 | Four benches × four states plus blue paint decal |
| toys | 6 | Log, trains, presents and wrapping mistake |
| characters | 9 | Tinsel, spare elf and sleigh |
| ui | 13 | Toolbox, four icons, run states, stretch panels and title |

## Integration

manifest.json is an array. Paths are relative to this directory. Dimensions include transparent padding. Every anchor is bottom-center. Frame numbers start at zero within each group and follow state order. For stations loop only frames 1 and 2. Use nearest-neighbour sampling at integer positions.

- Tiles have 128 × 128 opaque pixels. Sample (2, 2, 128, 128) inside each 132 × 132 PNG to repeat without gaps.
- Station art is 192 px wide on a shared 196 × 188 canvas. Toys are 44–56 px wide. Conveyor segments advance by 128 px on 132 × 50 canvases.
- Tinsel uses 286 × 244 canvases with space at right for cheer marks. Icons are 32 × 32 including padding.
- For nine-slice panels, try fixed insets of 14 px for the bubble, 22 px for parchment and 16 px for the chip, measured from file edges. The bubble has no tail.

## Production and limitations

Eight original built-in imagegen calls used the Pixel Cabin reference. One additional call used stations-reference.png to clear the counters. The original frames are in _sheets/v1-stations. Run node _sheets/slice-v2.cjs from this directory to slice stations-v2.png. Raw magenta sheets and prompts are in _sheets. Combine common with the named prompt in prompts.json. The retry used parts-prompt.txt. The first line sheet fused three props. Only its hopper row was used. The retry supplied separate parts. Roller movement comes from shifting the roller strip within one fixed frame. The fireplace shares its surround and workbenches share their lower fronts.

The tiles use reflected texture sections with matching edges, so symmetrical repeats can show over large surfaces. The hopper has a grey metal chute. Santa is baked into both desk states. Station counters are empty for separately drawn toys. The wrapped log is quite cylindrical. Walking poses differ subtly. Small generated details can shift between frames despite common anchors.

Checked the grey contact sheet, unique names, file dimensions, two-pixel clear borders, bright magenta removal, shared group sizes and opaque matching tile edges. No in-engine playback or panel stretching was tested.
