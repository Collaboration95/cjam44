<p align="center"><img src="assets/logo.svg" width="96" alt="C-JAM Santa hat logo"></p>

# C-JAM 44: Christmas Jam

Our entry for the **Vibe Coders Christmas Jam (feat. Base44)**, Singapore. A small Christmas game that teaches one idea by letting you play with it.

## Layout

| Path | What |
|---|---|
| [`docs/VISION.md`](docs/VISION.md) | The jam-wide vision: what we're making, the design bar, how we pick |
| [`docs/OPEN-QUESTIONS.md`](docs/OPEN-QUESTIONS.md) | Numbered questions still to answer |
| [`hack/EVENT.md`](hack/EVENT.md) | The event: schedule, format, what it means for us |
| [`ideas/elf-assembly-line/`](ideas/elf-assembly-line/) | **Idea 1, current focus.** Santa's new PM sets up the workshop line |
| [`ideas/missing-gift-tag/`](ideas/missing-gift-tag/) | Idea 2, parked. Yes/no questions to find the right parcel |
| [`prototype/elf-line/`](prototype/elf-line/) | Clickable UI/UX prototype (desktop demo view + phone landscape) |

## Run the prototype

```sh
cd prototype/elf-line && python3 -m http.server 8044
# open http://localhost:8044  (append ?view=phone to force the phone frame)
```

No build step, no dependencies.
