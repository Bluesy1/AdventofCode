# puzzle prompt: https://adventofcode.com/2026/day/3

import itertools

from ...base import StrSplitSolution, answer
from ...utils.tools import *


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer(349)
    def part_1(self) -> int:
        width = len(self.input[0])
        grid = {
            complex(i, j): c == '#'
            for i, row in enumerate(self.input)
            for j, c in enumerate(row)
        }
        trees = {i for i, v in grid.items() if v}
        square_count = 0
        for idx in trees:
            for k in range(1, width):
                corners = [
                    idx + complex(0, k),
                    idx + complex(k, 0),
                    idx + complex(k, k),
                ]
                square_count += all(c in trees for c in corners)
            
        return square_count

    @answer(1862)
    def part_2(self) -> int:
        width = len(self.input[0])
        grid = {
            complex(i, j): c == '#'
            for i, row in enumerate(self.input)
            for j, c in enumerate(row)
        }
        trees = {i for i, v in grid.items() if v}
        squares = set()
        for idx in trees:
            for a, b in itertools.product(range(width), repeat=2):
                if a == b == 0:
                    continue
                corners = frozenset((
                    idx,
                    idx + complex(a, b),
                    idx + complex(a + b, b - a),
                    idx + complex(b, -a),
                ))
                if all(c in trees for c in corners):
                    squares.add(corners)
            
        return len(squares)