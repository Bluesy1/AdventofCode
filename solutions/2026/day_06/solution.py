# puzzle prompt: https://adventofcode.com/2026/day/6

from ...base import StrSplitSolution, answer
from ...utils.tools import *

import networkx as nx

class Solution(StrSplitSolution):
    _year = 2026
    _day = 6

    @answer(600)
    def part_1(self) -> int:
        graph = nx.Graph()
        for line in self.input:
            from_node, *to_nodes = nums(line.replace("-", " "))
            for to_node in to_nodes:
                graph.add_edge(from_node, to_node)
        return nx.center(graph)[0]

    @answer('44,52')
    def part_2(self) -> str:
        
        E = {}
        def D(s):
            Q = deque([])
            Q.append((0,s))
            D = {}
            while Q:
                d,x = Q.popleft()
                if x in D:
                    continue
                D[x] = d
                for y in E[x]:
                    Q.append((d+1,y))
            return D
        
        for line in self.input:
            start, ends = line.split('-')
            ends = ends.split(',')
            E[start] = set(ends)

        for x,ys in sorted(E.items()):
            for y in ys:
                if y not in E:
                    E[y] = set()
                E[y].add(x)
        
        C = {}
        C['1'] = (47,30)
        C['2'] = (29,59)
        C['3'] = (56,35)
        assert '1' in E
        assert '2' in E
        assert '3' in E
        assert '2026' in E

        Ds = []
        for x,ys in E.items():
            if len(ys)==2:
                Ds.append(D(x))
        for x in E:
            if all(D[x]==Ds[0][x] for D in Ds):
                print(x)

        OPTS = {idx: [] for idx in range(4)}
        for idx in range(4):
            for x in range(100):
                for y in range(100):
                    ok = True
                    for name,(xx,yy) in C.items():
                        dname = abs(x-xx)+abs(y-yy)
                        if dname != Ds[idx][name]:
                            ok = False
                    if ok:
                        OPTS[idx].append((x,y))
                        #print(idx,x,y)

        for x in range(100):
            for y in range(100):
                ok = True
                for idx in range(4):
                    d_idx = abs(x-OPTS[idx][0][0])+abs(y-OPTS[idx][0][1])
                    if d_idx != Ds[idx]['2026']:
                        ok = False
                if ok:
                    return f"{x},{y}"
        assert False, "No solution found"