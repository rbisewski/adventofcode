def partOne(filename):
    lines = []
    with open(filename) as fh:
        for line in fh:
            lines.append(line.strip())

    rules = {}
    for line in lines:
        if " is " not in line:
            continue
        name, rule = line.split(" is ", 1)
        rules[name] = rule

    known = {}
    while "SHOVEL" not in known:
        for name, rule in rules.items():
            if name in known:
                continue

            if "at " in rule:
                x, y = rule[3:].split(",", 1)
                known[name] = (int(x), int(y))

            elif " from " in rule:
                offset_part, source = rule.split(" from ", 1)
                if source in known:
                    dx, dy = offset_part.split(",", 1)
                    sx, sy = known[source]
                    known[name] = (sx + int(dx), sy + int(dy))

            elif "between " in rule:
                first, second = rule[8:].split(" and ", 1)
                if first in known and second in known:
                    x1, y1 = known[first]
                    x2, y2 = known[second]
                    known[name] = ((x1 + x2) // 2, (y1 + y2) // 2)

    xcoord, ycoord = known["SHOVEL"]
    print(f"Part One: {xcoord},{ycoord}")

def partTwo(filename):
    import numpy as np

    rules = []
    with open(filename) as fh:
        for line in fh:
            rules.append(line.strip().split())

    names = []
    for rule in rules:
        for word in rule:
            if word.isalpha() and word.isupper():
                names.append(word)

    # make a dictionary of column index by name, for easy lookup when populating the matrix
    col = {}
    for index, name in enumerate(names):
        col[name] = index

    # create two 2D array that will serve as matrix
    # A => stores point names and their coefficients
    # b => stores the rules associated with that point
    A = np.zeros((len(rules), len(names)))
    b = np.zeros((len(rules), 2))

    # populate the matrices coefficients
    for row, rule in enumerate(rules):
        name = col[rule[0]]
        A[row, name] += 1

        # the "at" implies it is a coordinate pair (x, y)
        if rule[2] == "at":
            x, y = rule[3].split(",")
            b[row] = [int(x), int(y)]

        # the "from" implies this is: N - S = (dx, dy)
        elif rule[3] == "from":
            A[row, col[rule[4]]] -= 1
            x, y = rule[2].split(",")
            b[row] = [int(x), int(y)]

        # the "is between" implies this is: 2N - A - B = 0
        else:
            A[row, col[rule[0]]] += 1
            A[row, col[rule[3]]] -= 1
            A[row, col[rule[5]]] -= 1

    # get the vector x in Ax = b using least squares
    least_squares = np.linalg.lstsq(A, b, rcond=None)
    x, y = least_squares[0][col["X"]]

    print(f"Part Two: {round(x)},{round(y)}")

# ----
partOne("input1.txt")
partTwo("input1.txt")