def partOne(filename):
    items = {}
    with open(filename) as fh:
        for l in fh:
            line = l.strip()
            if line in items:
                items[line] += 1
            else:
                items[line] = 1

    sorted_items = dict(sorted(items.items(), key=lambda item: item[1], reverse=True))
    first = int(list(sorted_items)[0])
    second = int(list(sorted_items)[1])
    third = int(list(sorted_items)[2])

    total = first * second * third

    print(f"Part One: {total}")

def partTwo(filename):
    items = {}
    with open(filename) as fh:
        for l in fh:
            line = l.strip()
            if line in items:
                items[line] += 1
            else:
                items[line] = 1

    sorted_items = dict(sorted(items.items(), key=lambda item: item[1], reverse=False))
    first = int(list(sorted_items)[0])
    second = int(list(sorted_items)[1])
    third = int(list(sorted_items)[2])

    total = first * second * third

    print(f"Part Two: {total}")

# ----
partOne("input1.txt")
partTwo("input1.txt")