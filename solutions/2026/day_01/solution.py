# puzzle prompt: https://adventofcode.com/2026/day/1
import math

from ...base import IntSplitSolution, answer
from ...utils.tools import *


class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    # @answer(485695285)
    # def part_1(self) -> int:
        # counter = Counter(self.input)
        # first, second, third = counter.most_common(3)
        # return first[0] * second[0] * third[0]

    # @answer(104035328)
    # def part_2(self) -> int:
        # counter = Counter(self.input)
        # reverse_counter = Counter({k: -v for k, v in counter.items()})
        # first, second, third = reverse_counter.most_common(3)
        # return first[0] * second[0] * third[0]

    @answer((485695285, 104035328))
    def solve(self) -> tuple[int, int]:
        counter = Counter(self.input)
        top3 = counter.most_common(3)
        reverse_counter = Counter({k: -v for k, v in counter.items()})
        bottom3 = reverse_counter.most_common(3)
        return math.prod(x[0] for x in top3), math.prod(x[0] for x in bottom3)
