import itertools
import re
import time
from collections import deque


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if self.test else "input.txt"
        self.data = open(self.filename).read().rstrip()
        self.buttons = self.data.split(" ")

    def get_next_value(self, value: str, button: str):
        nums = re.findall(r"\d+", button)
        if "*" in button:
            num = int(nums[0])
            return str(int(value) * num)
        elif "/" in button:
            num = int(nums[0])
            return str(int(value) // num)
        elif "->" in button:
            a, b = nums
            return value.replace(a, b)
        elif button == "[oct]":
            return str(oct(int(value)))[2:]
        elif button == "[bksp]":
            if value == "0" or len(value) == 1:
                return "0"
            else:
                return value[:-1]
        else:
            num = nums[0]
            if value == "0":
                return num
            else:
                return value + num

    def part1(self):

        res = set()
        for button_perm in itertools.product(self.buttons, repeat=3):
            value = "0"
            for button in button_perm:
                value = self.get_next_value(value, button)
            res.add(value)

        return sum(map(int, res))

    def part2(self):

        start = "0"
        visited = set()
        q = deque([(start)])
        while q:
            value = q.popleft()

            if value in visited:
                continue
            visited.add(value)

            for button in self.buttons:
                new_value = self.get_next_value(value, button)

                if len(new_value) > 4:
                    continue

                q.append(new_value)

        return sum(map(int, visited))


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
