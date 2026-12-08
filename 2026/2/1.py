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
    res = 0
    for i in range(len(data)):
        j = COLOR_MAP[data[i]]
        if COLOR_MAP[data[i]] <= (res % 6):
            res += 6 - ((res % 6) - j)
        else:
            res += j - (res % 6)
    print(res)

