import math
from pprint import pprint
from copy import deepcopy
from dataclasses import dataclass

@dataclass
class LightInfo:
    x: int
    y: int
    cxns: set[int]

@dataclass
class Quad:
    pts: tuple[int, ...]
    north: tuple[int, int] = (-1, -1)
    south: tuple[int, int] = (-1, -1)
    east: tuple[int, int] = (-1, -1)
    west: tuple[int, int] = (-1, -1)

    @property
    def north_east(self)->int:
        return next(iter(set.intersection(set(self.north), self.east)))

    @property
    def north_west(self)->int:
        return next(iter(set.intersection(set(self.north), self.west)))

    @property
    def south_east(self)->int:
        return next(iter(set.intersection(set(self.south), self.east)))

    @property
    def south_west(self)->int:
        return next(iter(set.intersection(set(self.south), self.west)))

    def has_any_side(self)->bool:
        return (self.north != (-1,-1)
                or self.south != (-1,-1)
                or self.east != (-1,-1)
                or self.west != (-1,-1))


if __name__ == "__main__":
    with open("ex1.txt", "r") as handle:
        contents = handle.read().strip()
    lights: dict[int,set[int]] = {}
    for line in contents.split("\n"):
        location, csv_elems = line.strip().split('-')
        location = int(location)
        connections = [int(c) for c in csv_elems.split(',')]
        if location not in lights:
            lights[location] = set()
        for cxn in connections:
            lights[location].add(cxn)
            if cxn not in lights:
                lights[cxn] = set()
            lights[cxn].add(location)
    #pprint(lights)
    # lights with 2 cxns are corners
    # lights with 3 cxns are edges
    # lights with 4 cxns are middles
    # we know its a square
    # possible procedure: delete every light with 2 or 3 connections. then
    # repeat until only 1 remains
    lights_copy = deepcopy(lights)
    while True:
        edge_lights = [l for l, cxns in lights.items() if len(cxns) < 4]
        for edge_light in edge_lights:
            for connecting_light in lights[edge_light]:
                lights[connecting_light].remove(edge_light)
            del lights[edge_light]
        if len(lights) <= 1:
            break
    #pprint(lights)

    lights2: dict[int, LightInfo] = {}
    for light, cxns in lights_copy.items():
        lights2[light] = LightInfo(-1, -1, cxns)
    # lazy way to switch between example coords and puzzle coords
    if len(lights2) > 9:
        (lights2[1].y, lights2[1].x) = (47, 30)
        (lights2[2].y, lights2[2].x) = (29, 59)
        (lights2[3].y, lights2[3].x) = (56, 35)
    else:
        (lights2[1].y, lights2[1].x) = (11, 20)
        (lights2[2].y, lights2[2].x) = (10, 22)
        (lights2[3].y, lights2[3].x) = (12, 20)
    #pprint(lights2)
    # Need to calculate the light coords
    # how to know when traversing what direction you are going?
    # I know 1,2,3
    # calculate the diffs between those, then try walking the path?
    # ways to go from 3->2 in example
    # 3->8->7->5->2
    # 3->8->6->5->2
    # 3->8->6->9->2
    # 3->1->6->5->2
    # 3->1->6->9->2
    # 3->1->4->9->2
    # dist=4
    # how to know what moves were horiz/vert?
    # we need to consider not each node but each set of 4 that makes
    # up the smallest square as a unit.
    # By keeping these unit squares aligned we can ensure we travel
    # in straight lines.
    all_squares: set[tuple[int, ...]] = set()
    for point, info in lights2.items():
        for cxn_point1 in info.cxns:
            if cxn_point1 == point:
                continue
            for cxn_point2 in lights2[cxn_point1].cxns:
                if (cxn_point2 == cxn_point1
                    or cxn_point2 == point):
                    continue
                for cxn_point3 in lights2[cxn_point2].cxns:
                    if (cxn_point3 == cxn_point2
                        or cxn_point3 == cxn_point1
                        or cxn_point3 == point):
                        continue
                    if cxn_point3 in info.cxns:
                        sq_points = tuple(sorted((point, cxn_point1, cxn_point2, cxn_point3)))
                        all_squares.add(sq_points)
    quads = [Quad(sq) for sq in all_squares]
    #pprint(quads)
    pass
    # start with a random quad, pick sides arbitrarily, then move on to other quads
    # _ N _ _ N _ _ N _
    # W   E W   E W   E
    # _ S _ _ S _ _ S _
    # _ N _ _ N _ _ N _
    # W X E W   E W   E
    # _ S _ _ S _ _ S _
    # _ N _ _ N _ _ N _
    # W   E W   E W   E
    # _ S _ _ S _ _ S _
    first_quad = next(iter(quads))
    # try combos until one shows up
    def contains_side(side: tuple[int, int], square: tuple[int, ...]) -> bool:
        return side[0] in square and side[1] in square
    potential_sides = [
        (first_quad.pts[0], first_quad.pts[1]),
        (first_quad.pts[0], first_quad.pts[2]),
        (first_quad.pts[1], first_quad.pts[2]),
        (first_quad.pts[0], first_quad.pts[3]),
        (first_quad.pts[1], first_quad.pts[3]),
        (first_quad.pts[2], first_quad.pts[3]),
    ]
    for q in quads:
        if q is first_quad:
            continue
        for potential in potential_sides:
            if contains_side(potential, q.pts):
                first_quad.north = potential
                print("found north!")
                print(first_quad.north)
                break
        if first_quad.north != (-1, -1):
            break
    potential_sides = [(first_quad.north[0], x) for x in set.difference(set(first_quad.pts), first_quad.north)]
    for q in quads:
        if q is first_quad:
            continue
        for potential in potential_sides:
            if contains_side(potential, q.pts):
                first_quad.east = potential
                print("found east!")
                print(first_quad.east)
                break
        if first_quad.east != (-1, -1):
            break
    # now resolve south and west
    # the point that is common to both sides is the point which is on the opposite corner
    # If 2 adjacent sides are known then we can resolve the other 2 sides
    def resolve_quad(q: Quad)->bool:
        north_known = False
        south_known = False
        east_known = False
        west_known = False
        if q.north != (-1, -1):
            north_known = True
        if q.south != (-1, -1):
            south_known = True
        if q.east != (-1, -1):
            east_known = True
        if q.west != (-1, -1):
            west_known = True
        if north_known and south_known and east_known and west_known:
            return True
        def other_point(side: tuple[int,int], point: int) ->int:
            if side[0] == point:
                return side[1]
            return side[0]
        if north_known and east_known:
            q_common_point = next(iter(set.intersection(set(q.north), q.east)))
            q_isolated_point = next(iter(set.difference(set(q.pts), list(q.north) + list(q.east))))
            q.west = (other_point(q.north, q_common_point), q_isolated_point)
            q.south = (other_point(q.east, q_common_point), q_isolated_point)
            return True
        elif north_known and west_known:
            q_common_point = next(iter(set.intersection(set(q.north), q.west)))
            q_isolated_point = next(iter(set.difference(set(q.pts), list(q.north) + list(q.west))))
            q.east = (other_point(q.north, q_common_point), q_isolated_point)
            q.south = (other_point(q.west, q_common_point), q_isolated_point)
            return True
        elif south_known and east_known:
            q_common_point = next(iter(set.intersection(set(q.south), q.east)))
            q_isolated_point = next(iter(set.difference(set(q.pts), list(q.south) + list(q.east))))
            q.west = (other_point(q.south, q_common_point), q_isolated_point)
            q.north = (other_point(q.east, q_common_point), q_isolated_point)
            return True
        elif south_known and west_known:
            q_common_point = next(iter(set.intersection(set(q.south), q.west)))
            q_isolated_point = next(iter(set.difference(set(q.pts), list(q.south) + list(q.west))))
            q.east = (other_point(q.south, q_common_point), q_isolated_point)
            q.north = (other_point(q.west, q_common_point), q_isolated_point)
            return True
        return False

    resolve_quad(first_quad)

    def other_side(side: tuple[int, int], q: Quad)->tuple[int, int]:
        return tuple(set.difference(set(q.pts), side))
    # now start propogating to other quads
    while True:
        for seed_quad in quads:
            for q in quads:
                if q is seed_quad or not seed_quad.has_any_side():
                    continue
                if contains_side(seed_quad.north, q.pts):
                    q.south = seed_quad.north
                    q.north = other_side(q.south, q)
                elif contains_side(seed_quad.south, q.pts):
                    q.north = seed_quad.south
                    q.south = other_side(q.north, q)
                elif contains_side(seed_quad.east, q.pts):
                    q.west = seed_quad.east
                    q.east = other_side(q.west, q)
                elif contains_side(seed_quad.west, q.pts):
                    q.east = seed_quad.west
                    q.west = other_side(q.east, q)
        for q in quads:
            resolve_quad(q)
        break
    pprint(quads)
    pass
