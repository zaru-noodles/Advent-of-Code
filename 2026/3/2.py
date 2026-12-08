from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

with open("data.txt") as f:
    data = f.read().splitlines()
    rowLocations = set()
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == ".":
                continue
            rowLocations.add((x, y))

    res = 0
    for x1, y1 in rowLocations:
        for x2, y2 in rowLocations:
            if x2 < x1 or y2 <= y1:
                continue

            dx, dy = x2 - x1, y2 - y1
            res += (x1 - dy, y1 + dx) in rowLocations and (x2 - dy, y2 + dx) in rowLocations
        
    print(res)     