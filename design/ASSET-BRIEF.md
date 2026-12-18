# Asset brief v2: individual sprites, composed in code

## Feedback on round 1 (UI packs A–D)

- **B (Pixel Cabin) is the direction.** Its sprite sheet is the favourite: it reads as hand-made pixel art, not AI slop.
- **C (Paper Diorama) is the runner-up.** Keep its cut-paper charm but tone down the glossy, generated feel.
- **A and D are dropped.** A looks like generic AI slop; D is fine but not us.
- **No more fully composed AI scenes.** The composed mockups look bad. We generate **individual assets**, one file per object and state, and assemble the scene ourselves in the game.
- **The station palette is too big** in the mockups. Build/Paint/Wrap/Tag cards must not sit permanently across the bottom. They live in a small corner toolbox and only expand when needed (and during the introduction). So station icons must be small and simple.

## Look (style B)

- Crisp 32-bit-era pixel art (SNES/GBA detail level). Hard pixel edges, no blur, no gradients-as-airbrush, no painterly lighting.
- Dark 1-pixel-style outline on every object; light from the top-left.
- Palette anchors: Timber `#AD5934` · Pine `#20652C` · Candy red `#D92036` · Gold `#FFC542` · Snow `#FFFAF1` · Night `#1B3266`.
- **Camera:** the same front-facing 3/4 top-down view as `ui-packs/b-pixel-cabin/02-sprite-states.png` (style anchor; use it as the reference image if your tool accepts one). Every object uses that same angle and scale.
- The production line runs left → right, so benches and belts face the camera with their long side horizontal.

## How to generate (so assets are actually usable)

1. Generate in **category sheets**, each on a flat, pure **magenta `#FF00FF`** background, with objects on a strict grid with wide empty gaps. **No text labels, no drop shadows touching the background, nothing crossing cell boundaries.**
2. Slice each sheet into **one PNG per asset**: remove the magenta to transparency (ImageMagick `magick` is installed), trim, and add a 2px transparent pad.
3. Normalise scale: all world objects share one pixel scale (a station bench ≈ 192 px wide). Resize with **nearest-neighbour only**.
4. Animation frames of the same object must have **identical canvas size and anchor** so they don't jitter.
5. Write `manifest.json`: `{ "name", "file", "w", "h", "anchor": "bottom-center", "group", "frame" }`.
6. Make a `_contact-sheet.png` (all sliced assets on a grey grid with file names) for QA only.
