# puzzle prompt: https://adventofcode.com/2026/day/8

from math.integer import isqrt

from ...base import StrSplitSolution, answer
from ...utils.tools import *

class Solution(StrSplitSolution):
    _year = 2026
    _day = 8

    # @answer('dqgcpfcbfqgcbvdq')
    # def part_1(self) -> str:
    #     seed = self.input[0].split(" ")[1]
    #     start = nums(self.input[1])[0]
    #     length = nums(self.input[2])[0]
    #     idx = 1
    #     while len(seed) < start + length:
    #         seed += seed[idx-1:idx + idx-1][::-1]
    #         # print(f"Step {idx}: {seed}")
    #         idx += 1
    #     return seed[start-1:start + length-1]


    # @answer('pfvdqgbcpfvdqqfb')
    # def part_2(self) -> str:
    #     seed = self.input[0].split(" ")[1]
    #     start = nums(self.input[1])[0] + 100000000000000
    #     length = nums(self.input[2])[0]
    #     ret = ""
    #     for i in range(length):
    #         idx = get_char(start + i - 1, len(seed))
    #         print(idx)
    #         ret += seed[idx]
    #     return ret

    @answer(('dqgcpfcbfqgcbvdq', 'pfvdqgbcpfvdqqfb'))
    def solve(self) -> tuple[str, str]:
        seed = self.input[0].split(" ")[1]
        start = nums(self.input[1])[0]
        length = nums(self.input[2])[0]
        def get_char(i):
            # Find the inverse of
            # Tn = (n*(n+1))/2
            while i >= len(seed):
                x = i - len(seed)
                n = (isqrt(8 * x + 1) + 1) // 2
                offset = x - n * (n - 1) // 2
                i = 2 * n - 2 - offset
            return seed[i]
        part1 = "".join(get_char(start + i - 1) for i in range(length))
        start += 100000000000000
        part2 = "".join(get_char(start + i - 1) for i in range(length))
        return part1, part2
