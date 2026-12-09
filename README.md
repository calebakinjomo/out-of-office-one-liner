# Out-of-Office One-Liner

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/calebakinjomo/out-of-office-one-liner/rank.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/calebakinjomo/out-of-office-one-liner/reward.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500) on make.fun — a one-line out-of-office message a real person would actually set as their auto-reply.

## The line

> I'm away until Monday. My cat has claimed my keyboard as a bed, and I don't argue with her anymore.

## How it works

`main.py` is deterministic: it writes the same fixed line to `/output/entry.txt` on every run. Standard library only, no network.

```sh
python3 main.py
cat /output/entry.txt
```
