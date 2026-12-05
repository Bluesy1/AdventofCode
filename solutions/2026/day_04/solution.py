# puzzle prompt: https://adventofcode.com/2026/day/4

from ...base import StrSplitSolution, answer
from ...utils.tools import *

class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    @answer(8122)
    def part_1(self) -> int:
        total_cost = 0
        for line in self.input:
            for i in range(1, len(line)+1):
                init = [x for x in line[:i]]
                good = True
                for j in range(i, len(line)):
                    if init[j % i] == '?':
                        init[j % i] = line[j]
                    if init[j % i] != line[j] and line[j] != '?':
                        good = False
                        break
                if good:
                    total_cost += i
                    break
        return total_cost

    @answer(1902)
    def part_2(self) -> int:
        line = "".join(self.input)
        for i in range(1, len(line)+1):
            init = [x for x in line[:i]]
            good = True
            for j in range(i, len(line)):
                if init[j % i] == '?':
                    init[j % i] = line[j]
                if init[j % i] != line[j] and line[j] != '?':
                    good = False
                    break
            if good:
                return i
        raise ValueError("No valid period found")
