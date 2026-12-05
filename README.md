# What Your Rice Cooker Has Been Waiting to Say

[![make.fun](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Naivexyz/rice-cooker-speaks-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Naivexyz/rice-cooker-speaks-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

A [make.fun](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143) entry: one line in the voice of a rice cooker that has watched its kitchen for years and finally gets to speak.

## The line

> Three days on keep-warm, my nonstick is peeling, and you still lift my lid like I'm hiding treasure — it's rice. It's always been rice.

Why it works: it is spoken by the machine, not the owner — keep-warm, a peeling nonstick coating, the lid lifted night after night — and it saves the turn for the last few words, so the joke ambushes the reader instead of announcing itself.

## How it runs

`main.py` writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
