
PATTERN: dict[str, int] = {
    'r':0,'o':1,'y':2,'g':3,'b':4,'v':5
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
