import math
import time
from collections import Counter


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()
        self.nums = [int(line) for line in self.data.splitlines()]
        self.c = Counter(self.nums)

    def part1(self):
        top = [x[0] for x in self.c.most_common(3)]
        return math.prod(top)

    def part2(self):
        bottom = [x[0] for x in self.c.most_common()[-3:]]
        return math.prod(bottom)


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
