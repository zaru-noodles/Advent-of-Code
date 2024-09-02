from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

with open("data.txt") as f:
    data = f.read().splitlines()

grid = [[False]*1000 for _ in range(1000)]
for row in data:
    startX, startY, endX, endY = map(int, re.split("[a-z ,]+", row)[1:])

    for y in range(startY, endY+1):
        for x in range(startX, endX+1):
            if row.startswith("toggle"):
                grid[y][x] = not grid[y][x]

            elif row.startswith("turn off"):
                grid[y][x] = False

            else:
                grid[y][x] = True


print(sum(x.count(True) for x in grid))