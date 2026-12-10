# puzzle prompt: https://adventofcode.com/2026/day/10

import math
from heapq import heappush, heappop
from itertools import count

import networkx as nx

from ...base import StrSplitSolution, answer
from ...utils.tools import *


def step(state, d, grid):
    occupied = set(state)

    return tuple(sorted(
        ((
            p + d if grid.get(p + d) != '#' and p + d not in occupied
            else p
        )
        for p in state)
    ,   
    key=lambda z: (z.imag, z.real)))

def solve(starts, shelters, grid):
    width = int(max(p.real for p in grid)) + 1
    height = int(max(p.imag for p in grid)) + 1

    stride = width + 2
    size = (height + 2) * stride

    def idx(p):
        return (int(p.imag) + 1) * stride + int(p.real) + 1

    start = sum(1 << idx(p) for p in starts)
    goal = sum(1 << idx(p) for p in shelters)

    # Passable cells, with an impassable outer border.
    passable = [False] * size

    for p, ch in grid.items():
        if ch != '#':
            passable[idx(p)] = True

    # Directions: up, down, left, right.
    deltas = (-stride, stride, -1, 1)

    # Precompute cells from which each movement is legal.
    moves = []

    for d in deltas:
        valid = 0

        for p in range(size):
            q = p + d

            if passable[p] and passable[q]:
                valid |= 1 << p

        moves.append((d, valid))

    # Multi-source BFS: distance from every cell
    # to its nearest shelter.
    dist = [-1] * size
    bfs = deque()

    for p in shelters:
        i = idx(p)
        dist[i] = 0
        bfs.append(i)

    while bfs:
        p = bfs.popleft()

        for d in deltas:
            q = p + d

            if passable[q] and dist[q] == -1:
                dist[q] = dist[p] + 1
                bfs.append(q)

    # Admissible heuristic:
    # maximum distance of any robot to its nearest shelter.
    def heuristic(state):
        result = 0

        while state:
            bit = state & -state
            p = bit.bit_length() - 1

            d = dist[p]

            if d < 0:
                return float('inf')

            if d > result:
                result = d

            state ^= bit

        return result

    # A*
    serial = count()
    h = heuristic(start)

    heap = [(h, 0, next(serial), start)]
    best = {start: 0}

    while heap:
        f, g, _, state = heappop(heap)

        if g != best.get(state):
            continue

        if state & ~goal == 0:
            return g

        for delta, valid in moves:

            # Robots whose destination is empty can move.
            if delta > 0:
                moving = state & valid & ~(state >> delta)
                nxt = state ^ moving ^ (moving << delta)
            else:
                k = -delta
                moving = state & valid & ~(state << k)
                nxt = state ^ moving ^ (moving >> k)

            if nxt == state:
                continue

            ng = g + 1

            if ng >= best.get(nxt, float('inf')):
                continue

            best[nxt] = ng
            nh = heuristic(nxt)

            if nh != float('inf'):
                heappush(
                    heap,
                    (ng + nh, ng, next(serial), nxt)
                )

    raise ValueError("No solution found")

    
class Solution(StrSplitSolution):
    _year = 2026
    _day = 10
    separator = "\n\n"

    @answer(45048213504)
    def part_1(self) -> int:
        def solve_grid(grid: str) -> int:
            graph = nx.Graph()
            starts = set()
            ends = set()
            parsed = {
                complex(i, j): c 
                for i, row in enumerate(grid.splitlines())
                for j, c in enumerate(row)
                if c in ".@S"
            }
            for idx, c in parsed.items():
                if c == "@":
                    starts.add(idx)
                elif c == "S":
                    ends.add(idx)
                for neighbor in (idx + 1, idx - 1, idx + 1j, idx - 1j):
                    if neighbor in parsed:
                        graph.add_edge(idx, neighbor)
            acc = 0
            for start in starts:
                for end in ends:
                    try:
                        acc += nx.shortest_path_length(graph, start, end)
                    except nx.NetworkXNoPath:
                        pass
            return acc
        return math.prod(solve_grid(grid) for grid in self.input)

    @answer(974610000)
    def part_2(self) -> int:
        
        def solve_grid(grid: str) -> int:
            starts = set()
            ends = set()
            parsed = {
                complex(i, j): c 
                for i, row in enumerate(grid.splitlines())
                for j, c in enumerate(row)
                if c in ".@S#"
            }
            for idx, c in parsed.items():
                if c == "@":
                    starts.add(idx)
                elif c == "S":
                    ends.add(idx)
            return solve(starts, ends, parsed)
        return math.prod(solve_grid(grid) for grid in self.input)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
