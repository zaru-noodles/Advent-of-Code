from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

with open("data.txt") as f:
    data = f.read().splitlines()
    c = sorted(Counter(data).items(), key=lambda x: x[1], reverse=True)
    print(int(c[0][0]) * int(c[1][0]) * int(c[2][0]))
