import copy
import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()
        self.data = [line.split(": ")[1] for line in self.data.splitlines()]

        self.seed = self.data[0]
        self.pass_start = int(self.data[1])
        self.pass_length = int(self.data[2])

    def step(self, s, i):
        cop = s[i - 1 : i + i - 1]
        return s + cop[::-1]

    def part1(self):
        s = copy.deepcopy(self.seed)
        i = 1
        while len(s) < self.pass_start + self.pass_length:
            s = self.step(s, i)
            i += 1

        return s[self.pass_start - 1 : self.pass_start + self.pass_length - 1]

    def reverse(self, seed, pos):
        L = len(seed)
        while pos > L:
            m = pos - L

            N = 1
            i = 1
            while N * (N + 1) // 2 < m:
                N += i
                i += 1

            while N > 1 and (N - 1) * N // 2 >= m:
                N -= 1
            j = pos - (L + N * (N - 1) // 2) - 1
            pos = 2 * N - 1 - j
        return seed[pos - 1]

    def part2(self):

        start = self.pass_start + 100000000000000
        res = ""
        for pos in range(start, start + self.pass_length):
            res += self.reverse(self.seed, pos)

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
