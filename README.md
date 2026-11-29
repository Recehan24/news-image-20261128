# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Recehan24/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Recehan24/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The world on Saturday 28 November 2026, summed up in one image: a dense
newspaper front page — masthead "THE WORLD TODAY", one dominant hero panel
for Netanyahu offering to step aside so a rival can lead a unity
government first, and 20 further stories in 6 region groups (Middle East,
Europe & Ukraine, Asia, Americas, Markets & Tech, World), 21 stories in
total, plus a footer ticker (FAO–WFP: 16 hunger hotspots). Every story
happened or was first reported on 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) validates the committed
`entry.png` (1024×1024 PNG, under 1 MiB) and copies it unchanged to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` locally). Two runs
emit byte-identical output.

`gen_frontpage.py` draws `entry.png` from scratch with PIL — no network,
no clock, no randomness — so regenerating the image is deterministic too.

---

<sub>Entered on [make.fun](https://make.fun/?ref=chzz1ay6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
