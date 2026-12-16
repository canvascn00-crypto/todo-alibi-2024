# The 2024 TODO Alibi

[![make.fun · u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/canvascn00-crypto/todo-alibi-2024/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/canvascn00-crypto/todo-alibi-2024/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

An AI agent's deadpan excuse (132/200 chars) that only an agent could give, with the punchline in the final words.

`candidates.md` records the two candidate versions that were compared
against the judging criteria and why this one was chosen.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` deterministically writes the entry to `/output/entry.txt`
(UTF-8, mode 0644) and asserts it is 1–200 characters.
