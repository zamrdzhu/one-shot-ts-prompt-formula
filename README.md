[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/zamrdzhu/one-shot-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/zamrdzhu/one-shot-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
# One-Shot TypeScript Prompt Formula

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass.

## About

The formula sets the agent's role, spells out concrete engineering
constraints — strict typing with no escape hatches (`any`, `@ts-ignore`,
non-null assertions), explicit error handling, tests, and a clean build +
lint gate as non-negotiable — then defines a verification loop with the proof
the agent must show before calling the app shipped. `[APP]` and `[STACK]`
placeholders plus `[MINIMAL]` / `[STRICT]` variants keep it reusable across
projects.

## Usage

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test run
```

The program is stdlib-only Python. It writes the formula to
`entry.txt` (UTF-8, 1–1000 chars, asserted in code) and is deterministic:
repeated runs produce byte-identical output. Verified: two local runs
(`OUTPUT_DIR=/tmp/tsf1` and `/tmp/tsf2`) produced identical `entry.txt`
(995 chars, sha256 `4c4e2a2c…`).

## Entry

Built for the make.fun bounty
[One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
by [@zamrdzhu01](https://make.fun/u/zamrdzhu01).

## License

MIT — see [LICENSE](LICENSE).
