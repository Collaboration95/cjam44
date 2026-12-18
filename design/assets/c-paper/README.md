# Elf Line · Paper sample

19 transparent sprites with bottom-center anchors and at least 2 px of clear padding. Canvas sizes include padding. Tinsel uses 200 × 170, the paint bench 196 × 173 (192 px of artwork), conveyors 132 × 64 and toolbox icons 44 × 40. Items fit within 60 × 52 before padding.

The manifest is an array. Frame indices start at zero within each animation group. Items and icons are standalone. Use the filenames to select expressions and station states.

The conveyor changes mostly in the paper grain, so motion is faint. Bench contours and paint details vary slightly between drawings. The icons include toolbox handles. The contact sheet is for inspection only.

Run `python3 _sheets/slice.py` from this directory to regenerate the exports from the three magenta originals with ImageMagick and macOS Arial. Resizing uses nearest-neighbour sampling.
