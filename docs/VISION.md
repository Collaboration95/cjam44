# Vision: C-JAM 44

## One line

A tiny Christmas game where **you learn a real idea by getting it safely wrong first**.

## The design bar (borrowed from Kaya Caper: the flow, not the visuals)

1. **Clear goal**: one sentence, on screen ("Get this toy into the sleigh").
2. **Obvious first tap**: one thing glows; nothing else competes.
3. **Visible consequence**: every action changes the scene physically (a toy moves, paint splats, a parcel slides away).
4. **A short reveal**: the player *notices* the lesson; we never lecture it.

**The 5-second test:** hand someone the phone without explaining. Can they make a meaningful first move within five seconds? If not, the screen is wrong, not the player.

## Two ideas, one focus

| | Idea | Teaches | Status |
|---|---|---|---|
| 1 | [Elf Assembly Line](../ideas/elf-assembly-line/VISION.md) | Order matters; some jobs can run in parallel; find the bottleneck | **Focus** |
| 2 | [The Missing Gift Tag](../ideas/missing-gift-tag/VISION.md) | A good question rules out a lot whichever way it's answered | Parked |

Elf Line goes first because it carries the strongest picture (a cosy workshop you set up yourself) and its first tap is a drag, which reads well both in a live demo and in the hand.

## Look and feel

- **Camera:** looking down into Santa's log cabin at an angle, a Clash-of-Clans-style isometric village view, not flat overhead.
- **Art:** simple 16/32-bit pixel sprites. Dialogue characters are **flat paper-puppet cutouts** that pop into the scene. We'll make our own art; the [PtDesigns CC0 pack](https://ptdesigns.itch.io/winter-holidays-pixel-art-props-tiles) is the reference (and fallback).
- **Mood:** starts mostly empty with a few festive touches; *your* setup is what fills the room.
- **Logo:** a Santa hat. On desktop it sits on the top-left corner of the game screen.

## Two screens

| | Desktop (demo view) | Phone |
|---|---|---|
| Orientation | Browser window | **Landscape** (portrait shows "rotate me") |
| Frame | Large rounded play area, game-title ribbon above, Santa hat top-left, narrow tooltip panel on the right | Full bleed: the workshop gets the whole screen |
| Palette | Same corner toolbar | Tucked in a corner; tap to expand (like Apple Notes pencil tools) |
| Hints | Tooltip panel on the right | Small chip; mentor cutout speaks |

![desktop sketch](desktop-layout-sketch.png)

## Scope

- **Tonight:** one screen, Level 1 of Elf Line, first tap working end-to-end before any polish.
- **Then:** Levels 2–3. Levels 4–5 only if time allows.
- **Hosting:** Base44 (the event's platform). We write the game ourselves.
