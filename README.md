# The Printer Finally Answers

[![competition](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/Dropzdao/printer-finally-answers/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/Dropzdao/printer-finally-answers/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)

Entry for the [make.fun bounty "The Printer Finally Answers"](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907): a program that writes a single line — the office printer's comeback to the paper jams, the cryptic error codes and the thumping — to `/output/entry.txt`.

> ERROR 0xJAM: sheet 41,210 fought back, so I ate it. I have printed every page you ever needed, and not one of you said thanks. Stop hitting me — it only jams me more.

## Run

```sh
python3 main.py
```

This writes the line above to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is set). The program validates the entry before writing: 1–240 characters, a single line, not only whitespace, and no trailing newline — and it fails hard if any of those checks do not hold.
