[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · rank](https://make.fun/badge/news-image-20261129/huahhhas/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![make.fun · reward](https://make.fun/badge/news-image-20261129/huahhhas/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World Today — Sunday 29 November 2026

A newspaper front page summing up 29 November 2026's world news in one
1024×1024 image, built for the make.fun bounty
[news-image-20261129](https://make.fun/bounty/news-image-20261129).

## The six stories

1. **Taiwan** — The opposition KMT wins 11 of 22 mayor and county posts
   in Taiwan's local elections, and the nuclear referendum passes with
   62% voting yes (7.43m to 4.56m).
2. **Spain** — Spain votes in a snap general election: 38.7 million
   voters, 350 Congress seats, 176 for a majority.
3. **Afghanistan** — An explosion at a mining-explosives depot beside a
   school in Asadabad, Kunar, kills 10 and wounds 110, mostly children.
4. **Strait of Hormuz** — Iran's Revolutionary Guards say two tankers
   struck naval mines near Khasab; the claim is not yet independently
   confirmed.
5. **Davis Cup** — Spain reach the final in Bologna, beating Great
   Britain 2–0 behind Jodar and Alcaraz.
6. **California** — A magnitude 5.0 earthquake off Manhattan Beach
   rattles Los Angeles; no major damage is reported.

Sources: Reuters, The Hindu, BBC, India Today, Newsmriti, RealFeed —
reporting of 28–29 November 2026.

## How it works

`main.py` (Python 3, standard library only, no network) copies the
bundled `entry.png` — the finished front page — byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.png`. Running it twice produces identical
bytes. The page artwork was drawn with Pillow at build time
(see the build notes in the submission record, not in this repo).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
