import functools

PATTERN: dict[str, int] = {
    'r':0,'o':1,'y':2,'g':3,'b':4,'v':5
}

SORTING_WEIGHTS: dict[str, int] = {
    'r':10,'o':5,'y':6,'g':7,'b':8,'v':9
}

def move(start: str, dest: str) -> int:
    start_pos = PATTERN[start]
    dest_pos = PATTERN[dest]
    if start_pos >= dest_pos:
        dest_pos += len(PATTERN)
    return dest_pos - start_pos

if __name__ == "__main__":
    with open("input.txt") as handle:
        contents = handle.read()
    distance = 0
    prev = 'r'
    for c in contents.strip():
        distance += move(prev, c)
        prev = c
    print(distance)
    pass

    # sort order
    # rvbgyo
    contents_sorted = [c for c in str(contents.strip())]
    def my_cmp(a: str, b: str) -> int:
        return SORTING_WEIGHTS[b] - SORTING_WEIGHTS[a]
    contents_sorted = sorted(contents_sorted, key=functools.cmp_to_key(my_cmp))
    distance = 0
    prev = 'r'
    for c in contents_sorted:
        distance += move(prev, c)
        prev = c
    print(distance)
    pass
