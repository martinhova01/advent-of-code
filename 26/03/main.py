import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()

    def part1(self):
        grid = self.data.splitlines()

        res = 0

        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == ".":
                    continue

                for i in range(1, min(len(grid[y]) - x, len(grid) - y)):
                    if (
                        grid[y][x + i] == "#"
                        and grid[y + i][x] == "#"
                        and grid[y + i][x + i] == "#"
                    ):
                        res += 1

        return res

    def part2(self):
        grid = self.data.splitlines()

        res = 0

        for y in range(len(grid)):
            for x in range(len(grid[y])):
                for i in range(1, min(len(grid[y]) - x, len(grid) - y)):
                    if (
                        grid[y][x] == "#"
                        and grid[y][x + i] == "#"
                        and grid[y + i][x] == "#"
                        and grid[y + i][x + i] == "#"
                    ):
                        res += 1

                    for rot in range(1, i):
                        # upper left
                        if grid[y][x + rot] != "#":
                            continue
                        # upper right
                        if grid[y + rot][x + i] != "#":
                            continue
                        # lower right
                        if grid[y + i][x + i - rot] != "#":
                            continue
                        # lower left
                        if grid[y + i - rot][x] != "#":
                            continue
                        res += 1

        return res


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
