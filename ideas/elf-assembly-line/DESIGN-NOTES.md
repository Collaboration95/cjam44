# Elf Assembly Line: Design notes

Decisions carried over from the earlier design conversation, plus what the prototype settles.

## Screen

- Phone held in **landscape**. Camera looks down into Santa's log cabin at an angle (isometric, CoC village view), not straight overhead.
- Start mostly empty with a few festive touches, so setting up the workshop visibly changes the room.

## Art

- Simple 16- or 32-bit sprites.
- Dialogue: flat character cutouts that pop in like paper puppets. No fully rendered characters.
- Prototype uses the same **2:1 isometric** grid as the PtDesigns CC0 pack, so their Toymaker's Workshop props can replace placeholder shapes 1:1.

## Talking to the player (mentor dialog)

Reference: [`design/references/coc-mentor-dialog.png`](../../design/references/coc-mentor-dialog.png), a mobile base-builder tutorial advisor.

- A **large flat cutout** of the mentor rises from the **lower-left**, about 60% of screen height, over the live scene (not a full-screen dialog).
- A **white speech bubble** with a dark outline and **bold dark text** sits beside the face, tail pointing at the mentor.
- The scene dims slightly, and the toolbox and Run button hide while the mentor talks. Tap the bubble to advance.
- All characters are original (Tinsel the head elf); we borrow only the layout.

## Onboarding (Level 1)

- Mentor welcomes you, explains the job in ≤ 2 lines, hands over control.
- Teach stations **through play**, not a wall of instructions.
- **The desk parchment** is pointed out during onboarding. In later levels it's a reference to consult rather than a repeated tutorial.

## Station placement

- **Drag and drop stations directly into the cabin.** The parchment is a reference, not the build surface.
- Toolbar tucked into a corner by default; tapping expands a station palette (like Apple Pencil tools in Notes). Corner is flexible: the point is maximum landscape space for the workshop.
- Level 1: stations **snap to marked floor spots**.

## How toys move

- Workshop runs mainly **left → right**.
- Each table finishes its step and the half-finished toy **physically travels** to the next. No abstract connector lines, no invisible handoffs.
- **Little wooden roller conveyors** appear automatically between occupied spots.
- The same toy visibly changes: bare wood → built → painted → wrapped.
- Manual belt placement is saved for a later level, only if routing becomes the puzzle.

## Safe failure (the teaching trick)

| Wrong move | What the player sees |
|---|---|
| Paint before Build | Elf paints the empty bench; wood rolls on, still bare |
| Wrap before Build | Elf wraps a log; it arrives as a lumpy "gift" |
| Missing station | Toy arrives at the sleigh unfinished; Santa shakes head |
| Gap in the line | Belt stops at the gap; the toy waits (later levels: pile-up) |

Nothing is ever lost; you just rearrange and run again.

## Desktop demo view (from the sketch)

Rotated sketch: [`docs/desktop-layout-sketch.png`](../../docs/desktop-layout-sketch.png)

- Browser window framing a **large rounded play area**.
- **Game-title ribbon** above it (banner with forked ends).
- **Santa hat** perched on the top-left corner of the play area.
- **Narrow tooltip panel** to the right of the play area (goal, current hint, step checklist).
- Separate from the phone layout, which goes full-bleed with a tucked palette.

## Still open

See [`docs/OPEN-QUESTIONS.md`](../../docs/OPEN-QUESTIONS.md).
