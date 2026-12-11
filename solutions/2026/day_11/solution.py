# puzzle prompt: https://adventofcode.com/2026/day/11

from ...base import StrSplitSolution, answer
from ...utils.tools import *


class Solution(StrSplitSolution):
    _year = 2026
    _day = 11

    @answer(5083369)
    def part_1(self) -> int:
        acc = 2026
        for line in self.input:
            line = line.removeprefix("acc = ").strip()
            if " if acc " in line:
                if "<" in line:
                    comp = int(line.split("<")[1].strip())
                    if not acc < comp:
                        continue
                elif ">" in line:
                    comp = int(line.split(">")[1].strip())
                    if not acc > comp:
                        continue
                else:
                    assert False, f"Unknown comparison in line: {line}"
            if "- acc" in line:
                X = nums(line)[0]
                acc = X - acc
            elif "acc + " in line:
                X = nums(line)[0]
                acc = acc + X
            else:
                assert False, f"Unknown operation in line: {line}"
        return acc

    @answer(175503000579814)
    def part_2(self) -> int:
        intervals = [(2023, 2026)]

        for line in reversed(self.input):
            condition_match = re.search(r"if acc\s*([<>])\s*(-?\d+)", line)
            op, limit_val = None, None
            if condition_match:
                op, limit_val = condition_match.group(1), int(condition_match.group(2))
                action_part = line.split(" if ")[0].strip()
            else:
                action_part = line

            val = nums(action_part)[0]
                
            new_inters = []

            for L, R in intervals:
                if "acc +" in action_part:
                    prev_L, prev_R = L - val, R - val
                else:
                    prev_L, prev_R = val - R, val - L
                    
                if op is not None:
                    assert limit_val is not None
                    if op == '<':
                        # prev < limit_val
                        prev_L_cond = prev_L
                        prev_R_cond = min(prev_R, limit_val - 1)
                    elif op == '>':
                        # prev > limit_val
                        prev_L_cond = max(prev_L, limit_val + 1)
                        prev_R_cond = prev_R
                else:
                    prev_L_cond, prev_R_cond = prev_L, prev_R
                
                assert isinstance(prev_L_cond, int) and isinstance(prev_R_cond, int), f"prev_L_cond: {prev_L_cond}, prev_R_cond: {prev_R_cond}"
                if prev_L_cond <= prev_R_cond:
                    new_inters.append((prev_L_cond, prev_R_cond))
                    
                if op is not None:
                    assert limit_val is not None
                    if op == '<':
                        # condition not met: prev >= limit_val
                        prev_L_cond = max(L, limit_val)
                        prev_R_cond = R
                    elif op == '>':
                        # condition not met: prev <= limit_val
                        prev_L_cond = L
                        prev_R_cond = min(R, limit_val)
                        
                    if prev_L_cond <= prev_R_cond:
                        new_inters.append((prev_L_cond, prev_R_cond))
                else:
                    pass
                    
            # Simplify and merge intervals to keep them disjoint
            new_inters.sort()
            merged: list[tuple[int, int]] = []
            for cur_L, cur_R in new_inters:
                if not merged:
                    merged.append((cur_L, cur_R))
                else:
                    _, last_R = merged[-1]
                    if cur_L <= last_R + 1:
                        merged[-1] = (merged[-1][0], max(last_R, cur_R))
                    else:
                        merged.append((cur_L, cur_R))
            intervals = [(item[0], item[1]) for item in merged]
            
        # Calculate total size of all intervals
        total_ids = sum(R - L + 1 for L, R in intervals)
        return total_ids