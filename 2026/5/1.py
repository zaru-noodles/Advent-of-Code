from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

OPERATIONS = [lambda x: int(oct(x)[2:]), 
              lambda x: x*10 + 7,
              lambda x: x*10 + 1,
              lambda x: int(str(x).replace("0", "5")),
              lambda x: int(str(x).replace("1", "9")),
              lambda x: x * 7,
              lambda x: x * 6,
              lambda x: x // 3,
              lambda x: x // 10]

def dfs(cur, n):
    if n == 0:
        return {cur,}
    res = set()
    for fn in OPERATIONS:
        new = fn(cur)
        res |= dfs(new, n-1) | {new,} 
    return res

with open("data.txt") as f:
    data = f.read().splitlines()
    print(sum(dfs(0, 3)))