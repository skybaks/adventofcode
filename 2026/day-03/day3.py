

if __name__ == "__main__":
    with open("input.txt") as handle:
        contents = handle.read()
    pass

    trees: list[tuple[int, int]] = list()
    for y, l in enumerate(contents.split('\n')):
        for x, c in enumerate(l.strip()):
            if c == '#':
                trees.append((x,y))
    trees.sort()
    #print(trees)

    square_cache: list[list[tuple[int,int]]] = list()
    # How to find **SQUARES**
    # - pick a point
    # - look for a point with matching X coord
    # - take that as the size of the potential square
    for point in trees:
        for matching_y_point in (p for p in trees if p[1]==point[1] and p != point):
            length = abs(point[0] - matching_y_point[0])
            potential_y1 = (point[0], point[1] + length)
            potential_y2 = (matching_y_point[0], point[1] + length)
            if potential_y1 in trees and potential_y2 in trees:
                points_list = [point, matching_y_point, potential_y1, potential_y2]
                points_list.sort()
                if points_list not in square_cache:
                    square_cache.append(points_list)
    print(len(square_cache))

    rotated_cache = set()
    # How to find rotated squares
    # - pick a point
    # - assume it is the topmost-leftmost point in the potential square
    # - smallest rotated square is 1,-1
    # - start testing potential points by searching for things that are down
    #   and to the right
    for point in trees:
        for potential_next_point in (
                p for p in trees if p[0] > point[0] and p[1] > point[1]
            ):
            #print(point)
            #print(potential_next_point)
            (diff1, diff2) = (
                potential_next_point[0] - point[0],
                potential_next_point[1] - point[1]
            )
            #print(diff1)#3
            #print(diff2)#1
            potential_point3 = (
                potential_next_point[0] - diff2,
                potential_next_point[1] + diff1
            )
            if potential_point3 not in trees:
                continue
            potential_point4 = (
                potential_point3[0] - diff1,
                potential_point3[1] - diff2
            )
            if potential_point4 not in trees:
                continue
            found = (point, diff1, diff2)
            if found not in rotated_cache:
                rotated_cache.add(found)
            pass
        pass
    print(len(rotated_cache) + len(square_cache))
