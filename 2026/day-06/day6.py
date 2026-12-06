import math
from pprint import pprint
from copy import deepcopy
from dataclasses import dataclass

@dataclass
class LightInfo:
    x: int
    y: int
    cxns: set[int]


if __name__ == "__main__":
    with open("input.txt", "r") as handle:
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
    pprint(lights)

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
    pprint(lights2)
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
    print(math.sqrt(len(all_squares)))
    for sq in all_squares:
        if 1 in sq or 2 in sq or 3 in sq:
            print(sq)
    pass
