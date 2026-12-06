def partOne(filename):
    lines = []
    with open(filename) as fh:
        for line in fh:
            lines.append(line.strip())

    # get a list of lights and their neighbours
    neighbours = {}
    for line in lines:
        if not line:
            continue
        light_id, connected = line.split("-")
        light_id = int(light_id)
        neighbours.setdefault(light_id, set())

        for c in connected.split(","):
            other_id = int(c)
            neighbours[light_id].add(other_id)
            neighbours.setdefault(other_id, set()).add(light_id)

    # repeatedly strip away the outside (lights with fewer than 4 connections)
    # by searching for the edges/corners and then removing them and then updating the rest
    # keep doing that until there is basically just one element left
    while len(neighbours) > 1:
        outer_ring = []
        for light_id, connected_lights in neighbours.items():
            if len(connected_lights) < 4:
                outer_ring.append(light_id)

        for light in outer_ring:
            for other in neighbours.pop(light):
                neighbours[other].discard(light)

    middle_of_grid = neighbours.popitem()[0]
    print(f"Part One: {middle_of_grid}")

# ----
partOne("input1.txt")