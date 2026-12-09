from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy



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


locationMap = defaultdict(lambda: set(adjDict.keys()))
queue = deque([(1, 0), (0, 1)])
found = set()
for src, dests in adjDict.items():
    if len(dests) == 2:
        dst1, dst2 = dests.pop(), dests.pop()
        locationMap[(0, 0)] &= {src,}
        locationMap[(1, 0)] &= {dst1,}
        locationMap[(0, 1)] &= {dst2,}
        found |= {src, dst1, dst2}
        break

while queue:
    x, y = queue.popleft()

    dests = adjDict[next(iter(locationMap[(x, y)]))]
    finished = True
    for newX, newY in ((x+1, y), (x, y+1)):
        if newX >= 41 or newY >= 41 or len(locationMap[(newX, newY)]) == 1:
            continue 

        locationMap[(newX, newY)] &= dests - found
        if len(locationMap[(newX, newY)]) == 1:
            found.add(next(iter(locationMap[(newX, newY)])))
            queue.append((newX, newY))
        else:
            finished = False
    if not finished:
        queue.append((x, y))

inverseLocationMap = dict(map(lambda x: (x[1].pop(), x[0]), locationMap.items()))
print(inverseLocationMap[1])
print(inverseLocationMap[2])
print(inverseLocationMap[3])
print(inverseLocationMap[2026])







    
    