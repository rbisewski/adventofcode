def partOne(filename):
    map = []
    with open(filename) as fh:
        for line in fh:
            map.append(list(line.strip()))

    rows = len(map)
    cols = len(map[0])

    total = 0
    for r in range(rows):
        for c in range(cols):
            if map[r][c] != '#':
                continue

            # cycle thru a range of all possible side lengths for the squares, up to the maximum size
            max_side = min(rows - 1 - r, cols - 1 - c)
            for d in range(1, max_side + 1):
                if (map[r][c + d] == '#' and map[r + d][c] == '#' and map[r + d][c + d] == '#'):
                    total += 1

    print(f"Part One: {total}")

def partTwo(filename):
    map = []
    with open(filename) as fh:
        for line in fh:
            map.append(list(line.strip()))

    rows = len(map)
    cols = len(map[0])

    tree_coords = []
    for r in range(rows):
        for c in range(cols):
            if map[r][c] == '#':
                tree_coords.append((r, c))

    # treat every ordered pair of distinct trees as one edge of a square
    trees = set(tree_coords)
    edge_matches = 0

    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1

            # rotate step (dr, dc) 90 degrees to get the other two corners
            corner3 = (r2 - dc, c2 + dr)
            corner4 = (r1 - dc, c1 + dr)

            if corner3 in trees and corner4 in trees:
                edge_matches += 1

    total = edge_matches // 4
    print(f"Part Two: {total}")

# ----
partOne("input1.txt")
partTwo("input1.txt")