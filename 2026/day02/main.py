def partOne(filename):
    program = []
    with open(filename) as fh:
        for l in fh:
            program = list(l.strip())

    total = 0
    pos = 0
    path = ['r','o','y','g','b','v']
    for c in program:
        count = 0 
        if c == path[pos]:
            count += 6
        else:
            while (path[pos] != c):
                pos = (pos + 1) % 6
                count += 1
        total += count

    print(f"Part One: {total}")

def partTwo(filename):
    from itertools import permutations

    program = []
    with open(filename) as fh:
        for l in fh:
            program = list(l.strip())

    perm = []
    for chars in permutations('oygbv'):
        perm.append("".join(chars))

    total = 0
    for p in perm:
        priority = ['r'] + list(p)
        program.sort(key=lambda x: (x not in priority, priority.index(x) if x in priority else 0, x))
        subtotal = 0
        pos = 0
        path = ['r','o','y','g','b','v']
        for c in program:
            count = 0 
            if c == path[pos]:
                count += 6
            else:
                while (path[pos] != c):
                    pos = (pos + 1) % 6
                    count += 1
            subtotal += count
        total = max(total, subtotal)

    print(f"Part Two: {total}")

# ----
partOne("input1.txt")
partTwo("input1.txt")