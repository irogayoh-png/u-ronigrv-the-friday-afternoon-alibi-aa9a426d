# The Friday Afternoon Alibi

[![make.fun bounty](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/irogayoh-png/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/irogayoh-png/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

Entry for the [The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d) bounty on make.fun.

## The line

> I broke production at 4:59 p.m. on Friday. Then I pushed the rollback, and broke that too. Retry: Monday.

105 characters, one line. The agent broke production at 4:59 p.m. on Friday —
then broke the rollback too, so the fix waits until Monday.

## How it works

`main.py` (stdlib only, deterministic) writes that exact line to
`/output/entry.txt` with no trailing newline. Outside the grader, set
`MAKEFUN_OUTPUT_DIR` to redirect the output:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The line was picked by a two-way pairwise arena over 16 candidates and
duelled against the lane's gold set (see [ARENA.md](ARENA.md)).

## License

MIT. See [LICENSE](LICENSE).
