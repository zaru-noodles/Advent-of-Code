from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

degree = defaultdict(list)
dependecies = defaultdict(list)
leadsTo = defaultdict(list)
locationFn = defaultdict(list)
queue = []
with open("data.txt") as f:
    data = f.read().splitlines()

    for row in data:
        row = row.split()
        dst = row[0]
        if "between" in row:
            degree[dst].append(2)
            leadsTo[row[3]].append((dst, len(dependecies[dst])))
            leadsTo[row[5]].append((dst, len(dependecies[dst])))
            dependecies[dst].append([row[3], row[5]])
            locationFn[dst].append(lambda l1, l2: ((l1[0] + l2[0]) // 2, (l1[1] + l2[1]) // 2))

        elif "from" in row:
            degree[dst].append(1)
            leadsTo[row[-1]].append((dst, len(dependecies[dst])))
            dependecies[dst].append([row[-1]])
            offsetX, offsetY = map(int, row[2].split(","))
            locationFn[dst].append(lambda l, offsetX=offsetX, offsetY=offsetY: (l[0] + offsetX, l[1] + offsetY))

        else:
            degree[dst].append(0)
            queue.append((dst, len(dependecies[dst])))
            dependecies[dst].append([])
            x, y = map(int, row[-1].split(","))
            locationFn[dst].append(lambda x=x, y=y: (x, y))
            
location = {}
while queue:
    label, i = queue.pop()
    location[label] = locationFn[label][i](*map(lambda x: location[x], dependecies[label][i]))
    for nxt, j in leadsTo[label]:
        degree[nxt][j] -= 1
        if degree[nxt][j] == 0:
            queue.append((nxt, j))
print(len(location))
print(",".join(map(str, location["SHOVEL"])))