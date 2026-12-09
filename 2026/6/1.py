from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

def bfs(adjDict, maxSteps, src):
    queue = deque([(0, src)])
    res = set()
    seen = set()

    while queue:
        steps, cur = queue.pop()

        if cur in seen:
            continue
        seen.add(cur)

        if steps == maxSteps:
            res.add(cur)
            continue

        for nxt in adjDict[cur]:
            queue.appendleft((steps+1, nxt))

    return res


with open("data.txt") as f:
    data = f.read().splitlines()
    adjDict = defaultdict(set)

    for row in data:
        src, dests = row.split("-")
        src = int(src)
        dests = set(map(int, dests.split(",")))
        for dst in dests:
            adjDict[src].add(dst)
            adjDict[dst].add(src)

    corners = []
    for src, dests in adjDict.items():
        if len(dests) == 2:
            corners.append(src)

    maxSteps = len(adjDict) ** 0.5 - 1
    res = set(adjDict.keys())
    for src in corners:
        res &= bfs(adjDict, maxSteps, src)
    print(res)
    