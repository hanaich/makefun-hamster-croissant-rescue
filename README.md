# Hamster vs. Croissant: The Wordless Rescue

[![make.fun · u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hanaich/makefun-hamster-croissant-rescue/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hanaich/makefun-hamster-croissant-rescue/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

One wordless comedy picture: a tiny hamster in a red bandana, feet braced
and slipping on a cozy kitchen counter, hauling an enormous bakery
croissant with a checkered tea towel tied around it like a rescue harness.
Crumbs, flour paw prints, an empty plate, and one bead of sweat tell the
whole story — no words anywhere.

## Run

```bash
python3 main.py
```

Writes the picture (1024×1024 PNG, under 1 MiB) to `/output/entry.png`,
with a local fallback when `/output` is not writable. The program
self-validates the PNG signature, dimensions, and size gate, and is
fully deterministic.
