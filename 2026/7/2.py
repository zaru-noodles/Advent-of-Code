from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy
import z3

s = z3.Solver()
with open("data.txt") as f:
    data = f.read().splitlines()

for row in data:
    row = row.split()
    dstX, dstY = z3.Reals(f"{row[0]}_x {row[0]}_y")
    if "between" in row:
        l1X, l1Y = z3.Reals(f"{row[3]}_x {row[3]}_y")
        l2X, l2Y = z3.Reals(f"{row[5]}_x {row[5]}_y")
        s.add(dstX == (l1X + l2X) / 2, dstY == (l1Y + l2Y) / 2)

    elif "from" in row:
        lX, lY = z3.Reals(f"{row[-1]}_x {row[-1]}_y")
        offsetX, offsetY = map(int, row[2].split(","))
        s.add(dstX == lX + offsetX, dstY == lY + offsetY)

    else:
        x, y = map(int, row[-1].split(","))
        s.add(dstX == x, dstY == y)

if s.check() == z3.sat:
    m = s.model()
    print(f"{m[z3.Real('X_x')]},{m[z3.Real('X_y')]}")

    