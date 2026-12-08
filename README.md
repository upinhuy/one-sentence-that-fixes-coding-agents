# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/upinhuy/one-sentence-that-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/upinhuy/one-sentence-that-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system-prompt line for AI coding agents —
a fix for the broken verification loop. Entry for the
[make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before saying done, run the tests and check every API you called against the real library; report anything you could not verify instead of claiming it works.

157 characters. It names the exact behavior — run the tests, verify every
API call against the real library, report what could not be verified —
so it pastes into a system prompt or `CLAUDE.md` unchanged, and it closes
the loop agents otherwise skip: declaring work done without checking it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the sentence to `/output/entry.txt` and refuses to write
anything outside the 1–200 character gate.

## Referral

Try make.fun: https://make.fun/r/hv9zk8y5

## License

MIT — see [LICENSE](LICENSE).
