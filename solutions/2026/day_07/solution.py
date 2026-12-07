# puzzle prompt: https://adventofcode.com/2026/day/7

from ...base import StrSplitSolution, answer
from ...utils.tools import *

import z3

class Solution(StrSplitSolution):
    _year = 2026
    _day = 7

    @answer('15286,14726')
    def part_1(self) -> str:
        known_coords: dict[str, tuple[int, int]] = {}
        offset_coords: dict[str, tuple[str, int, int]] = {}
        between_coords: dict[str, tuple[str, str]] = {}
        for line in self.input:
            if "is at" in line:
                location, coords = line.split(" is at ")
                x,y = nums(coords)
                known_coords[location] = (x, y)
            elif "from" in line:
                location, offset = line.split(" is ")
                offset, from_ = offset.split(" from ")
                x,y = nums(offset)
                offset_coords[location] = (from_, x, y)
            elif "between" in line:
                location, between = line.split(" is between ")
                loc1, loc2 = between.split(" and ")
                between_coords[location] = (loc1, loc2)
            else:
                raise ValueError(f"Unknown line: {line}")
        
        # print(f"Known coords: {known_coords}")
        # print(f"Offset coords: {offset_coords}")
        # print(f"Between coords: {between_coords}")
        # return
        
        def get_location(loc: str) -> tuple[int, int]:
            if loc in known_coords:
                return known_coords[loc]
            elif loc in offset_coords:
                offset, x, y = offset_coords.pop(loc)
                base_x, base_y = get_location(offset)
                known_coords[loc] = (base_x + x, base_y + y)
                return known_coords[loc]
            else:
                assert loc in between_coords, f"Unknown location: {loc}"
                a, b = between_coords.pop(loc)
                x1, y1 = get_location(a)
                x2, y2 = get_location(b)
                known_coords[loc] = ((x1 + x2) // 2, (y1 + y2) // 2)
                return known_coords[loc]
        
        x,y = get_location("SHOVEL")
        return f"{x},{y}"

    @answer('11719,14667')
    def part_2(self) -> str:
    
        solver = z3.Solver()
        variables = {}
        
        def mk_vars(S):
            if S not in variables:
                variables[S] = (z3.Real(f"{S}_x"), z3.Real(f"{S}_y"))

        for line in self.input:
            if "is at" in line:
                location, coords = line.split(" is at ")
                x,y = nums(coords)
                mk_vars(location)
                solver.add(variables[location][0] == x)
                solver.add(variables[location][1] == y)
            elif "from" in line:
                location, offset = line.split(" is ")
                offset, from_ = offset.split(" from ")
                x,y = nums(offset)
                mk_vars(location)
                mk_vars(from_)
                solver.add(variables[from_][0] + x == variables[location][0])
                solver.add(variables[from_][1] + y == variables[location][1])
            elif "between" in line:
                location, between = line.split(" is between ")
                loc1, loc2 = between.split(" and ")
                mk_vars(location)
                mk_vars(loc1)
                mk_vars(loc2)
                solver.add(variables[loc1][0] + variables[loc2][0] == 2*variables[location][0])
                solver.add(variables[loc1][1] + variables[loc2][1] == 2*variables[location][1])
            else:
                raise ValueError(f"Unknown line: {line}")
        solver.check()
        
        assert solver.check() == z3.sat
        model = solver.model()
        x = model[variables["X"][0]]
        y = model[variables["X"][1]]
        return f"{x},{y}"