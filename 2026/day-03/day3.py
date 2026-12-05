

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
    print(trees)

    square_cache: list[list[tuple[int,int]]] = list()
    # How to find **SQUARES**
    # - pick a point
    # - look for a point with matching X coord
    # - take that as the size of the potential square
    for point in trees:
        for matching_y_point in (p for p in trees if p[1]==point[1] and p != point):
            length = abs(point[0] - matching_y_point[0])
            #print(point)
            #print(matching_y_point)
            #print(length)
            potential_y1 = (point[0], point[1] + length)
            potential_y2 = (matching_y_point[0], point[1] + length)
            #print(potential_y1)
            #print(potential_y2)
            if potential_y1 in trees and potential_y2 in trees:
                points_list = [point, matching_y_point, potential_y1, potential_y2]
                points_list.sort()
                if points_list not in square_cache:
                    square_cache.append(points_list)
            pass
        pass
    print(len(square_cache))