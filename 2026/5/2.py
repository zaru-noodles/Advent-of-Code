from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy
import sys

sys.setrecursionlimit(10000)
OPERATIONS = [lambda x: int(oct(x)[2:]), 
              lambda x: x*10 + 7,
              lambda x: x*10 + 1,
              lambda x: int(str(x).replace("0", "5")),
              lambda x: int(str(x).replace("1", "9")),
              lambda x: x * 7,
              lambda x: x * 6,
              lambda x: x // 3,
              lambda x: x // 10]

def dfs(cur, seen):
    if cur > 9999 or cur in seen:
        return

    seen.add(cur)
    for fn in OPERATIONS:
        dfs(fn(cur), seen)

with open("data.txt") as f:
    data = f.read().splitlines()
    seen = set()
    dfs(0, seen)
    print(sum(seen))