from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

OPERATIONS = {"NOT": "~", "AND": "&", "OR": "|", "LSHIFT": "<<", "RSHIFT": ">>", "is": "is_", "as": "as_", "in": "in_", "if": "if_"}

with open("data.txt") as f:
    data = f.read().splitlines()

parsedData = []
for row in data:
    if row.endswith("-> b"):
        continue

    for old, new in OPERATIONS.items():
        row = row.replace(old, new)

    exp, var = row.split(" -> ")
    parsedData.append(f"{var} = {exp}")

a = 0
b = 3176
while True:
    unusedData = [] 
    for exp in parsedData:
        try:
            exec(exp)
        except NameError:
            unusedData.append(exp)

    if not unusedData:
        break

    parsedData = unusedData
    
print(a)