# Elf Assembly Line: Vision

> "Get this toy into the sleigh."

## Premise

You're **Santa's new PM**, here to get the workshop running. (Opening options, not locked: the old manager quit, or Santa forgot to set things up.) A mentor character welcomes you, says what the job is in two lines, then hands over control quickly.

## What it teaches

Small-scale **supply-chain / process optimisation**: see where work flows, merges, splits or piles up, then rearrange the workshop to improve it. The toy itself stays simple.

- Level 1 reveal: **order matters**. Paint before Build and the elf paints an empty bench; nothing breaks, you just see it.
- Level 2 reveal: **some jobs must wait; others can run in parallel** (the tag can be made while the toy is built).
- Level 3 reveal: **find the backed-up station** and fix it.

## Core loop

1. Read the order (goal line + the parchment on the desk).
2. **Drag stations** from the corner palette onto marked floor spots in the cabin.
3. Wooden roller belts **snap in automatically** between occupied spots.
4. **Run the line.** The same toy physically travels left → right, changing from bare wood → built → painted → wrapped → sleigh.
5. Watch what happens, rearrange, run again.

Short **turns**, not a real-time clock.

## Screen (phone, landscape)

- Isometric look-down into the log cabin (Clash-of-Clans village angle).
- Room starts mostly empty: fireplace, a small tree, Santa's desk with the **parchment**.
- Floor spots glow where stations can go. Sleigh at the right/exit end, wood crate at the left/start.
- Palette tucked in one corner; tap to expand.

## Characters

Flat paper-puppet cutouts that pop in from the edge for dialogue. Pixel sprites for elves at their stations.

## Levels

| # | Name | New idea | Win |
|---|---|---|---|
| 1 | First Toy | Stations + order (Build → Paint → Wrap) | One wrapped toy in the sleigh |
| 2 | Two Orders | Shared Wrap station; parallel Make Tag; outputs split by tag/destination | Both orders out in ≤ N turns |
| 3 | The Pile-up | A backed-up station; add/move a worker | Output per turn goes up |
| 4–5 | (stretch) | Manual belt routing if routing becomes the puzzle | — |

See [DESIGN-NOTES.md](DESIGN-NOTES.md) for the detailed decisions and [LEVELS.md](LEVELS.md) for level specs.
