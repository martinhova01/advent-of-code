import itertools
import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()
        self.colors = "roygbv"

    def solve(self, line):
        for l in range(1, len(line) + 1):
            for perm in itertools.product(self.colors, repeat=l):
                matches = True
                for i, c in enumerate(line):
                    if c == "?":
                        continue
                    if c == perm[i % len(perm)]:
                        continue
                    matches = False
                    break

                if not matches:
                    continue

                return l

        raise Exception("No solution found")

    def part1(self):
        s = 0
        for line in self.data.splitlines():
            s += self.solve(line)
        return s

    def part2(self):
        code = self.data.replace("\n", "")
        n = len(code)
        for l in range(1, n + 1):
            seen = [None] * l
            for i, c in enumerate(code):
                if c == "?":
                    continue
                r = i % l
                if seen[r] is None:
                    seen[r] = c
                elif seen[r] != c:
                    break
            else:
                return l
        raise Exception("No solution found")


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
