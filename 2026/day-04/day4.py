

def equal_with_wildcards(test_val: str, compare_val: str)->str | None:
    result = ''
    for (t, c) in zip(test_val, compare_val):
        if t == c or c == '?':
            result += t
        elif t == '?':
            result += c
        else:
            return None
    return result

def test_symmetry(seq: list[str], contains_wildcards: bool) -> bool:
    if not contains_wildcards:
        # naiive soln, no wildcard handling
        for i in range(len(seq) - 1):
            if ((len(seq[i]) == len(seq[i+1]) and seq[i] != seq[i+1])
                or not seq[i].startswith(seq[i+1])):
                return False
        return True
    # advanced soln, considering wildcards
    #print(seq)
    pattern = seq[0]
    for i in range(len(seq) - 1):
        pattern = equal_with_wildcards(pattern, seq[i+1])
        if not pattern:
            break
    else:
        return True

    return False

def find_min_symmetry(barcode: str) -> int:
    symmetry = 1
    #print(barcode)
    while symmetry < len(barcode):
        test_seq = []
        for i in range(len(barcode[::symmetry])):
            test_seq.append(barcode[i*symmetry:i*symmetry+symmetry])
        if test_symmetry(test_seq, '?' in barcode):
            break
        symmetry += 1
    return symmetry

if __name__ == "__main__":
    with open("input.txt", "r") as handle:
        contents = handle.read().strip()

    total_instructions = 0
    for line in contents.split('\n'):
        num_instructions = find_min_symmetry(line)
        total_instructions += num_instructions
    print(total_instructions)

    num_instructions = find_min_symmetry(contents.replace('\n', ''))
    print(num_instructions)
