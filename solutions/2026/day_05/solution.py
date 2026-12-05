# puzzle prompt: https://adventofcode.com/2026/day/5

from ...base import TextSolution, answer
from ...utils.tools import *

from ._input import get_nexts # def get_nexts(n) -> Generator[int | Any, Any, None]: (hardcoded)

class Solution(TextSolution):
    _year = 2026
    _day = 5

    @answer(19411)
    def part_1(self) -> int:
        seen = {0}
        for _ in range(3):
            seen |= {next_n for n in seen for next_n in get_nexts(n)}
                    
        return sum(seen)

    @answer(40602650)
    def part_2(self) -> int:
        seen = set()
        to_visit = {0}
        while to_visit:
            n = to_visit.pop()
            if n in seen:
                continue
            seen.add(n)
            for next_n in get_nexts(n):
                if next_n < 10000 and next_n not in seen:
                    to_visit.add(next_n)
                    
        return sum(seen)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
