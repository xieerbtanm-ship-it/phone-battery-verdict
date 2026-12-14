# Phone Battery Verdict

[![make.fun bounty](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/xieerbtanm-ship-it/phone-battery-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/xieerbtanm-ship-it/phone-battery-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

A one-line entry for the make.fun bounty "What your phone battery really thinks of you": a phone battery at 3% delivering a brutally honest verdict on its owner's life choices, in 25 words or fewer.

## Entry

> Three percent, and you still spent your last charge watching a man fold fitted sheets instead of texting your sister back.

122 characters, 21 words.

## How to run

Requires Python 3 (standard library only).

```bash
python3 main.py
```

The program validates the line (UTF-8, 1–200 characters, at most 25 words, single line, no leading/trailing whitespace), writes it exactly — with no trailing newline — to `/output/entry.txt` (falling back to `./output/entry.txt` if `/output` is not writable), then reads it back and verifies a byte-exact match before printing a confirmation.
