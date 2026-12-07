import math
import re
import time
from collections import deque

import networkx as nx


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()

    def bfs(self, G: nx.Graph, start):

        visited = set()
        q = deque([(start, 0)])
        while q:
            node, l = q.popleft()
            if node in visited:
                continue
            visited.add(node)

            if G.degree(node) < 4:
                return l

            for n in G.neighbors(node):
                q.append((n, l + 1))

        raise Exception("No edge found")

    def part1(self):

        G = nx.Graph()

        for line in self.data.splitlines():
            nums = list(map(int, re.findall(r"\d+", line)))
            u, vs = nums[0], nums[1:]
            for v in vs:
                G.add_edge(u, v)

        print(G)

        lengts = {}

        for node in G.nodes:
            l = self.bfs(G, node)
            lengts[node] = l

        return max(lengts, key=lengts.get)

    def part2(self):

        G = nx.Graph()

        for line in self.data.splitlines():
            nums = list(map(int, re.findall(r"\d+", line)))
            u, vs = nums[0], nums[1:]
            for v in vs:
                G.add_edge(u, v)

        N = int(math.sqrt(len(G)))

        grid = [[None for _ in range(N)] for _ in range(N)]

        start = min(G.nodes, key=G.degree)
        placed = {start}
        row = [start]
        node = next(iter(G[start]))
        while True:
            row.append(node)
            placed.add(node)
            if G.degree(node) == 2:
                # at a corner
                break
            node = next(n for n in G[node] if n not in placed and G.degree(n) < 4)

        grid = [row]
        for _ in range(N - 1):
            row = [next(n for n in G[above] if n not in placed) for above in grid[-1]]
            placed.update(row)
            grid.append(row)

        print(grid)

        if self.test:
            return orient(grid, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7)
        return orient(grid, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)


def orient(grid, targets, wanted):
    pos = {v: (c, r) for r, row in enumerate(grid) for c, v in enumerate(row)}

    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):

                def transform(v):
                    x, y = pos[v]
                    if swap:
                        x, y = y, x
                    return sx * x, sy * y

                x1, y1 = transform(1)
                dx, dy = targets[1][0] - x1, targets[1][1] - y1

                def place(v):
                    x, y = transform(v)
                    return x + dx, y + dy

                if all(place(v) == t for v, t in targets.items()):
                    return place(wanted)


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
