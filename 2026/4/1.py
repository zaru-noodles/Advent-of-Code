from collections import deque, defaultdict, Counter
import re
from functools import cache
import itertools
from heapq import heappop, heappush
import math
import numpy

def verify(barcode, length):
    instructions = [None] * length
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue

        if instructions[i % length] is None:
            instructions[i % length] = barcode[i]
        elif instructions[i % length] != barcode[i]:
            return False
    return True

with open("data.txt") as f:
    data = f.read().splitlines()

    res = 0
    for barcode in data:
        for length in range(1, len(barcode) + 1):
            if verify(barcode, length):
                res += length
                break
    print(res)