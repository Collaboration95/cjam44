# Elf Assembly Line: Levels

## Level 1: First Toy (guided setup)

- **Goal line:** "Get this toy into the sleigh."
- **Given:** wood crate (start), 3 marked floor spots, sleigh (end), parchment on the desk.
- **Palette:** Build, Paint, Wrap.
- **Recipe (parchment):** Build → Paint → Wrap.
- **First tap:** the corner toolbar pulses. Tapping it opens the palette; the first card wiggles; floor spots glow while dragging.
- **Win:** one wrapped, painted toy rolls into the sleigh. Confetti and a one-line reveal: "Order matters."
- **Prototype status:** playable in `prototype/elf-line/`.

## Level 2: Two Orders (merge and split)

- Two toy lines (e.g. train + teddy) **share one Wrap station**, then split by name tag / destination.
- Add a **Make Tag** elf; the tag can be made *while* the toy is built.
- Turn counter: the player can finish in fewer turns by starting both together.
- **Reveal:** some jobs have to wait; others can run in parallel.

## Level 3: The Pile-up (one optimisation)

- One station is slow (takes 2 turns); toys stack up in front of it.
- The player can **add or move a worker** (one spare elf).
- Show output per turn before/after.
- **Reveal:** fix the bottleneck, not the fastest station. Exact rule still open.

## Levels 4–5: stretch

Only if there's time. Candidate: manual belt routing when the room has an obstacle (fireplace, tree).
