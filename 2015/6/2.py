from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

with open("data.txt") as f:
    data = f.read().splitlines()

grid = [[0]*1000 for _ in range(1000)]
for row in data:
    startX, startY, endX, endY = map(int, re.split("[a-z ,]+", row)[1:])

    for y in range(startY, endY+1):
        for x in range(startX, endX+1):
            if row.startswith("toggle"):
                grid[y][x] += 2

            elif row.startswith("turn off"):
                grid[y][x] = max(0, grid[y][x]-1)

            else:
                grid[y][x] += 1


print(sum(sum(x) for x in grid))