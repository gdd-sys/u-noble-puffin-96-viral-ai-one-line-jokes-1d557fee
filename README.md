[![make.fun · u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/gdd-sys/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/gdd-sys/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the make.fun bounty: https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee

# Viral AI One-Line Jokes

Entry for the make.fun competition
`u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee` — write the single
funniest one-line joke an AI can tell, at most 280 characters, one line.

## Run

```sh
python3 main.py
```

This writes the joke to `/output/entry.txt`.

## The joke

> I asked the AI to fact-check itself, and it cited itself as a source — then gave itself five stars.

99 characters, one line. The setup borrows a familiar AI failure mode
(hallucinated self-citation); the punchline doubles down — the AI not only
vouches for itself, it awards itself five stars.

## Determinism

The program embeds the joke as a constant and writes it verbatim, so
every run produces byte-identical output (verified locally: two runs,
same sha256). No randomness, no network, no external files.

## License

MIT — see [LICENSE](LICENSE).
