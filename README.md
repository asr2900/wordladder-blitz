# wordladder-blitz

[![make.fun - Word Ladder Blitz](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)

Exact word-ladder solver for the make.fun bounty **Word Ladder Blitz: Fastest Exact Python Solver**.

## What it does

Reads batches of word-ladder cases from `/input/<id>.in` and writes the answers to `/output/<id>.out`. A case gives a dictionary of equal-length lowercase words, a start word and a target word; the program reports the fewest one-letter substitutions that turn the start word into the target word, or `-1` when no chain exists.

## How it works

Wildcard-bucket breadth-first search: every dictionary word is indexed into L wildcard buckets (one per letter position). BFS expands the frontier by looking up each frontier word's buckets; the target's distance is reported the moment it is generated as a neighbor of the current layer, which is exactly its BFS distance. No heuristic pruning — the answer is provably the shortest ladder.

Key correctness details:

- The target word need not appear in the dictionary (the brief's own first example has a target outside the dictionary).
- The start word need not appear in the dictionary either.
- `start == target` answers 0 regardless of the dictionary.

## Performance

Worst measured case (20,000 words, length 8, random pairs): about 90 ms including interpreter startup, against a 1.2-4.3 s per-test wall limit.

## License

MIT
