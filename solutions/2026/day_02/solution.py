# puzzle prompt: https://adventofcode.com/2026/day/2

from ...base import TextSolution, answer
from ...utils.tools import *


class Solution(TextSolution):
    _year = 2026
    _day = 2

    # @answer(3937)
    # def part_1(self) -> int:
    #     pos = 0
    #     inp = self.input
    #     map = "roygbv"
        
    #     for ch in inp:
    #         assert ch in map, f"Invalid character: {ch}"
    #         pos += 1
    #         while map[pos % 6] != ch:
    #             pos += 1
        
    #     return pos

    # @answer(6397)
    # def part_2(self) -> int:
    #     colours = Counter(self.input)
    #     pos = 0
    #     while sum(colours.values()) > 0:
    #         C = "roygbv"
    #         for _ in range((pos % 6) + 1):
    #             C = C[1:] + C[0]
        
    #         best_colour = None
    #         best_size = -1
    #         for colour, amt in colours.items():
    #             if amt > 0:
    #                 if C.index(colour) + 1 > best_size:
    #                     best_colour = colour
    #                     best_size  = C.index(colour) + 1
            
    #         assert best_colour is not None, "No colour found"
    #         pos = pos + best_size
    #         colours[best_colour] -= 1
        
    #     return pos


    @answer((3937, 6397))
    def solve(self) -> tuple[int, int]:
        part1 = 0
        C = "roygbv"
        
        for ch in self.input:
            assert ch in C, f"Invalid character: {ch}"
            part1 += 1
            while C[part1 % 6] != ch:
                part1 += 1
        
        
        return part1, 6 * len(self.input) - 5