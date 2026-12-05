import math

if __name__ == "__main__":
    with open("input.txt", "r") as handle:
        contents = handle.read()
    counts: dict[int, int] = dict()
    for l in contents.split('\n'):
        if not l:
            continue
        l_as_int = int(l)
        if l_as_int not in counts:
            counts[l_as_int] = 0
        counts[l_as_int] += 1
    counts_list = list(counts.items())
    print(counts_list)
    counts_list.sort(key=lambda x: x[1], reverse=False)
    top_3 = [x[0] for x in counts_list[0:3]]
    print(top_3)
    print(math.prod(top_3))
