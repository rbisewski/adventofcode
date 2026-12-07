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

# ----
partOne("input1.txt")