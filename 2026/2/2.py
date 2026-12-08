from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

COLOR_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("data.txt") as f:
    data = f.read().strip()
    colorCount = [0] * 6

    for color in data:
        colorCount[COLOR_MAP[color]] += 1

    cur = 0
    res = 0
    while any(x != 0 for x in colorCount):
        prev = cur
        while colorCount[cur] == 0:
            cur -= 1
            cur %= 6

        if cur <= prev:
            res += 6 - (prev - cur)
        else:
            res += cur - prev
        res += (colorCount[cur] - 1) * 6
        colorCount[cur] = 0

    print(res)
