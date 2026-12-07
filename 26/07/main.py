import re
import time

import sympy as sp


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()

    def find(self, c):

        if c in self.coords:
            return self.coords[c]

        ins = self.instructions[c]
        if ins[0] == "from":
            other_c = self.find(ins[-1])

            x, y = (ins[1], ins[2])

            self.coords[c] = (other_c[0] + x, other_c[1] + y)
            return (other_c[0] + x, other_c[1] + y)

        elif ins[0] == "between":
            a, b = self.find(ins[1]), self.find(ins[2])

            self.coords[c] = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

            return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)

        raise Exception("char not found")

    def part1(self):

        self.instructions = {}
        self.coords = {}

        for line in self.data.splitlines():
            if "at" in line:
                nums = list(map(int, re.findall(r"\d+", line)))
                words = line.split(" ")
                a = words[0]

                self.instructions[a] = ("at", nums[0], nums[1])
                self.coords[a] = (nums[0], nums[1])

            elif "from" in line:
                nums = list(map(int, re.findall(r"-?\d+", line)))
                words = line.split(" ")
                a = words[0]
                self.instructions[a] = ("from", nums[0], nums[1], words[-1])

            else:
                words = line.split(" ")
                self.instructions[words[0]] = ("between", words[-3], words[-1])

        return self.find("SHOVEL")

    def locate(self, text, name):
        lines = [l for l in text.splitlines() if l.strip()]
        result = []
        for axis in (0, 1):
            S = {}
            sym = lambda n: S.setdefault(n, sp.Symbol(n))
            eqs = []
            for line in lines:
                w = line.split()
                if " is at " in line:
                    eqs.append(sym(w[0]) - int(re.findall(r"-?\d+", line)[axis]))
                elif " from " in line:
                    d = int(re.findall(r"[-+]\d+", line)[axis])
                    eqs.append(sym(w[0]) - sym(w[-1]) - d)
                else:
                    eqs.append(2 * sym(w[0]) - sym(w[-3]) - sym(w[-1]))
            sol = sp.linsolve(eqs, list(S.values()))
            (vals,) = sol
            result.append(vals[list(S).index(name)])
        return tuple(result)

    def part2(self):
        return self.locate(self.data, "X")


def main():
    start = time.perf_counter()

    # s = Solution(test=True)
    # print("---TEST---")
    # print(f"part 1: {s.part1()}")
    # print(f"part 2: {s.part2()}\n")

    s = Solution()
    print("---MAIN---")
    print(f"part 1: {s.part1()}")
    print(f"part 2: {s.part2()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


main()
