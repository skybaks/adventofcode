from pprint import pprint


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
    while True:
        edge_lights = [l for l, cxns in lights.items() if len(cxns) < 4]
        for edge_light in edge_lights:
            for connecting_light in lights[edge_light]:
                lights[connecting_light].remove(edge_light)
            del lights[edge_light]
        if len(lights) <= 1:
            break
    pprint(lights)
    pass
