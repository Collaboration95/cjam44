# Asset brief v3: higher definition, generic stations, composable

## Feedback on v2 (pixel set)

- The low-res pixel set **overshot**: too chunky and low-definition. The *original* pack B sheet and **pack C (paper cut-out)** were the right fidelity.
- **Pack C is now the favourite**: cut-out characters with a white paper border, and the floor reading as a real **3D space** (a diorama stage seen from above).
- Still: no AI-composed gameplay screens. We compose the game in code from:
  1. one **empty room plate** (background only: no line, no stations, no characters on the floor's middle band), and
  2. **individual sprites** per object and state, drawn to match the plate's camera.
- **Generalise:** Paint, Wrap and Tag are generic stations that work on any toy. Only Build is toy-specific in output. Toys are data: each toy type has a `plain` and a `painted` sprite; wrapping always produces the same generic gift.

## Camera and scale (all sets)

- High 3/4 view looking down at about 35–40°, **front-facing**: the production line runs horizontally left → right across the floor, and the floor visibly recedes (3D diorama).
- Room plate: **1920×1080**. Leave the **middle-lower band of the floor empty** (roughly y 560–900) for the line.
- Sprite scale relative to the plate: a station bench ≈ **300 px** wide; a toy ≈ **90 px**; Tinsel's waist-up portrait ≈ **620 px** tall; the sleigh ≈ **300 px** wide.

## Required files (canonical names, transparent PNG unless noted)

| Folder | Files |
|---|---|
| `room/` | `room-plate.png` (opaque 1920×1080, empty floor band; Santa's desk with a parchment in a back corner is fine) |
| `line/` | `hopper-idle`, `hopper-dispense`, `conveyor-1`, `conveyor-2` (a straight wooden roller segment ≈ 220 px, 2 frames) |
| `stations/` | `build-`, `paint-`, `wrap-` × `idle`, `work-1`, `work-2`, `blocked` (12 files; **empty counter**, elf baked in, identical canvas per station) + `paint-splat` |
| `toys/` | `log`, `train-plain`, `train-painted`, `teddy-plain`, `teddy-painted`, `gift`, `gift-tagged`, `wrapped-log` |
| `characters/` | `tinsel-happy`, `tinsel-worried`, `tinsel-cheer` (same canvas), `sleigh-empty`, `sleigh-half`, `sleigh-full` (same canvas) |
| `ui/` | `icon-build`, `icon-paint`, `icon-wrap`, `icon-tag` (simple, distinct silhouettes: hammer, brush, bow, tag) |

## Method

1. Generate the **room plate first**, then pass it as a reference image for every sprite sheet so the angle and lighting match.
2. Sprite sheets on flat magenta `#FF00FF`, strict grid, wide gaps, **no labels**; slice to transparent PNGs, trim, 2px pad, and give same-group frames an identical canvas and bottom-centre anchor.
3. `manifest.json`: `{ "set", "assets": [{ "name", "file", "w", "h" }], "layout": { "line_y": <plate y where bench bottoms sit>, "line_x0", "line_x1", "counter_from_bottom": <px from a bench's bottom edge to its counter top>, "belt_top_from_bottom": <same for the conveyor> } }`.
4. `_contact-sheet.png` for QA only.
