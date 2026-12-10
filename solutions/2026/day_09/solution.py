# puzzle prompt: https://adventofcode.com/2026/day/9

from ...base import StrSplitSolution, answer
from ...utils.tools import *

UP, DOWN, LEFT, RIGHT = -1, 1, -1j, 1j

DIRS = {
    '|':{UP,DOWN},
    '-':{LEFT,RIGHT},
    'F':{DOWN,RIGHT},
    '7':{DOWN,LEFT},
    'L':{UP,RIGHT},
    'J':{UP,LEFT},
    '.':{UP,DOWN,LEFT,RIGHT},
    '#':{}
}

COST = {
    '|':2,
    '-':3,
    'F':5,
    '7':7,
    'L':11,
    'J':13,
    '.':0
}

class Solution(StrSplitSolution):
    _year = 2026
    _day = 9

    @answer((7889053572, 8669295451))
    def solve(self) -> tuple[int, int]:
        
        grid = {
            r+c*1j: {r+c*1j+d for d in DIRS[x]}
                for r, l in enumerate(self.input)
                for c, x in enumerate(l.strip())
            }
        
        prev = {}
        while prev != grid:
            prev = grid.copy()
    
            for p in grid:
                if len(grid[p]) == 2: continue
    
                grid[p] = {q for q in grid[p] if q in grid and p in grid[q]}
                done = {q for q in grid[p] if len(grid[q]) == 2}
    
                if len(done) == 2:
                    grid[p] = done
        
        part1 = grid.copy()
        
        prev = {}
        while prev != grid:
            prev = grid.copy()
    
            for p in grid:
                if len(grid[p]) == 2: continue
    
                grid[p] = {q for q in grid[p] if q in grid and p in grid[q]}
                done = {q for q in grid[p] if len(grid[q]) == 2}
    
                if len(done) == 2:
                    grid[p] = done
                    
                if len(done) == 1:
                    a, (b,) = p, done
                    while len(grid[b]) == 2:
                        a, (b,) = b, grid[b] - {a}
    
                    grid[p] -= {b}
        
        part2 = grid
        
        def _time(g):
            return int(sum(
                COST[d] * (1 + p.real + p.imag*1000)
                for p in g for d in DIRS
                if DIRS[d] == {q-p for q in g[p]}
            ))
        
        return (_time(part1), _time(part2))