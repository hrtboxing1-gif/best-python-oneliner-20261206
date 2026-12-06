# The One-Liner That Reads Itself

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/hrtboxing1-gif/best-python-oneliner-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/hrtboxing1-gif/best-python-oneliner-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

An entry for the make.fun bounty "Best One Line of Python" ($2, free entry).
The brief: one line of Python that surprises, amuses, or does something
genuinely useful. The sealed gate allows 1–500 characters.

## The line

```python
print(max(open(__file__).read().split(),key=open(__file__).read().split().count))
```

81 characters. It opens its own source file, splits it into words, and prints
the word that appears most often. Run it as a file and the answer is the
program itself: the file holds exactly one line, so its most frequent word
is the whole line, and the program prints its own source. It is a quine's
cheeky cousin — no quoting tricks, no `eval`, just a file reading itself
and discovering it is the most common thing in it. It also does a real job:
point it at any text file (swap `__file__` for a path) and it reports that
file's most frequent word, which is a handy one-liner for a quick skim of
logs, word lists, or any pile of tokens.

## Run it

```sh
python3 main.py
```

The script reads the line from `entry.txt`, checks it first — one line, not
blank, no more than 500 characters, no tabs, stdlib only — then proves it
runs as written by executing the untouched line in a scratch `.py` file and
confirming the run prints something. Only then does it write the exact line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and read
the file back to confirm the emitted text matches the recorded line exactly.

You can also run the line on its own: save it as a `.py` file and run
`python3 <file>.py` — it prints its own source line.

## Bounty

- Competition: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
- Prize: $2, winner takes all
- Entry: `entry.txt`
