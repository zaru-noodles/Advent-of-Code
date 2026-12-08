from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

with open("data.txt") as f:
    data = f.read().splitlines()
    rowLocations = []
    for row in data:
        rowLocations.append(list(filter(lambda i: row[i] == "#", range(len(row)))))

    res = 0
    for y in range(len(rowLocations)-1):
        row = rowLocations[y]

        for i in range(len(row)-1):
            for j in range(i+1, len(row)):
                otherY = y + row[j] - row[i] 
                res += otherY < len(rowLocations) and data[otherY][row[i]] == "#" and data[otherY][row[j]] == "#"
    print(res)     