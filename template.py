import copy
import functools
import itertools
import re
import sys
import time
from collections import Counter, defaultdict, deque
from functools import cache

import networkx as nx
import numpy as np
from tqdm import tqdm

sys.path.append("../..")
from utils import adjacent4, adjacent8, directions4, directions8, manhattanDist


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()

    def part1(self):
        return None

    def part2(self):
        return None


def main():
    start = time.perf_counter()

    s = Solution(test=True)
    print("---TEST---")
    print(f"part 1: {s.part1()}")
    print(f"part 2: {s.part2()}\n")

    s = Solution()
    print("---MAIN---")
    print(f"part 1: {s.part1()}")
    print(f"part 2: {s.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


main()
