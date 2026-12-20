#!/usr/bin/env python3.13
"""Word Ladder Blitz entry: exact shortest one-letter-substitution ladder lengths.

Reads /input/<id>.in, writes /output/<id>.out. Input format:
    T
    then per case: "N L" line, "start target" line, N dictionary words (one per line)
Output: one line per case: the fewest substitutions start->target, or -1.

Notes on correctness:
- The target word need not be in the dictionary (see example ex1: warm is not a
  dictionary word yet the answer is 4). The start word need not be either.
- Plain layer BFS: the target's distance is reported the moment it is generated
  as a neighbor of the current layer, which is exactly its BFS distance. No
  heuristic pruning that could miss a shorter path.
"""
import os
import sys
from collections import defaultdict


def solve_case(start, target, words):
    if start == target:
        return 0
    length = len(start)
    # wildcard buckets over dictionary words: pattern -> word list
    buckets = defaultdict(list)
    for w in words:
        for j in range(length):
            buckets[w[:j] + '\x00' + w[j + 1:]].append(w)
    visited = {start}
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        for w in frontier:
            for j in range(length):
                for cand in buckets[w[:j] + '\x00' + w[j + 1:]]:
                    if cand == target:
                        return dist
                    if cand not in visited:
                        visited.add(cand)
                        nxt.append(cand)
        frontier = nxt
    return -1


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else '/input'
    dst = sys.argv[2] if len(sys.argv) > 2 else '/output'
    for name in os.listdir(src):
        if not name.endswith('.in'):
            continue
        with open(os.path.join(src, name), 'rb') as f:
            toks = f.read().split()
        pos = 0
        t = int(toks[pos]); pos += 1
        out = []
        for _ in range(t):
            # line 2 of a case: "L N" — word length, then dictionary size
            _l = int(toks[pos]); pos += 1
            n = int(toks[pos]); pos += 1
            start = toks[pos].decode(); pos += 1
            target = toks[pos].decode(); pos += 1
            words = [toks[pos + i].decode() for i in range(n)]
            pos += n
            out.append(str(solve_case(start, target, words)))
        os.makedirs(dst, exist_ok=True)
        with open(os.path.join(dst, name[:-3] + '.out'), 'wb') as f:
            f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
