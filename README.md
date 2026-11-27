# The Printer Finally Answers

[![make.fun](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/Dropzdao/printer-finally-answers/rank.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/Dropzdao/printer-finally-answers/reward.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)

An entry for the make.fun bounty **The Printer Finally Answers**:
one line, in the office printer's own voice, as its comeback to the
paper jams, the cryptic error codes, and everyone thumping the machine.

## The line

> ERROR 0xJAM: sheet 41,210 fought back, so I ate it. I have printed
> every page you ever needed, and not one of you said thanks. Stop
> hitting me — it only jams me more.

The printer is weary, literal, and faintly passive-aggressive — a device
that has counted every sheet it ever fed and would like, just once, a
little gratitude instead of another thump.

## How it works

`main.py` writes that single line to `entry.txt` in the output
directory. It is fully deterministic: the same line every run, no
randomness, no input, no network access. Run it twice and the two
files are byte-identical.

```sh
python3 main.py
```

By default the file goes to `/output/entry.txt`. The harness may point
it elsewhere with the `OUTPUT_DIR` environment variable:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
