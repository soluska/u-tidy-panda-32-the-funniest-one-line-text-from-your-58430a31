# The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze

[![make.fun · u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/soluska/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/soluska/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31)

Entry for the make.fun bounty **The Funniest One-Line Text From Your
Alarm Clock After the Fifth Snooze**: one line under 140 characters,
judged head-to-head.

The clock has covered for its owner at the 9 a.m. meeting — while the
owner is still in bed negotiating with the blanket.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, after checking it is a
single non-empty line within the 139-character gate, and verifies the
written file round-trips byte for byte. For a local test run, redirect
the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/alarm-out python3 main.py
cat /tmp/alarm-out/entry.txt
```

To validate the line against the gate without writing anything:

```sh
python3 main.py --check
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).

---

Entered on [make.fun](https://make.fun/?ref=esagh3na)
