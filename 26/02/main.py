import time
from collections import Counter


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()

    def part1(self):
        colors = "roygbv"
        i = 0
        for c in self.data:
            i += 1
            while c != colors[i % len(colors)]:
                i += 1

        return i

    def part2(self):
        program = self.data
        c = Counter(program)
        colors = "roygbv"
        i = 0

        while not all(x == 0 for x in c.values()):
            left = {x for x in c if c[x] > 0}
            possible_next = {}
            for l in left:
                j = 1
                while l != colors[(i + j) % len(colors)]:
                    j += 1
                possible_next[l] = j

            _next = max(possible_next, key=possible_next.get)

            i += possible_next[_next]
            c[_next] = max(0, c[_next] - 1)

        return i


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
