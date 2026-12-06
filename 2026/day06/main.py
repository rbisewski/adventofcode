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

def partTwo(filename):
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

    # lay out the lights on a unit grid starting at (0, 0)
    start_id = 1
    grid_pos = {start_id: (0, 0)}
    queue = [start_id]
    while queue:
        current = queue.pop(0)
        cx, cy = grid_pos[current]

        for n in neighbours.get(current, ()):
            if n in grid_pos:
                continue

            # collect coordinates of neighbours of n that are already placed
            placed_adj = []
            for neighbour in neighbours.get(n, ()):
                if neighbour in grid_pos:
                    placed_adj.append(grid_pos[neighbour])

            # get a list of lights already on the grid
            occupied = set(grid_pos.values())

            # loop through a list of places where the lights could be
            candidates = [
                (cx + 1, cy),
                (cx - 1, cy),
                (cx, cy + 1),
                (cx, cy - 1),
            ]
            for nx, ny in candidates:
                # if already on the grid, then skip
                if (nx, ny) in occupied:
                    continue

                # make sure (nx, ny) is adjacent (distance 1) to all already-placed neighbours of n
                fits_all = True
                for px, py in placed_adj:
                    if abs(nx - px) + abs(ny - py) != 1:
                        fits_all = False
                        break

                if fits_all:
                    grid_pos[n] = (nx, ny)
                    queue.append(n)
                    break

    # positions for light IDs 1,2,3
    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    # try all 8 combinations of flipping and rotating (90-degree turns)
    x_coord = 0
    y_coord = 0
    for flip_x in (False, True):
        for turns in range(1,4):

            # take the points on the grid and transform them to make a dictionary of transformed coordinates
            transformed = {}
            for id, (x, y) in grid_pos.items():
                tx = -x if flip_x else x
                ty = y
                for _ in range(turns):
                    tx, ty = ty, -tx
                transformed[id] = (tx, ty)

            # find how much to shift so light ID=1 lands on (47, 30)
            ax1, ay1 = anchors[1]
            rx1, ry1 = transformed[1]
            dx = ax1 - rx1
            dy = ay1 - ry1

            # check if coords for light IDs 1,2,3 match the anchors...
            matched = True
            for id, (x, y) in anchors.items():
                if id not in transformed:
                    matched = False
                    break
                sx = transformed[id][0] + dx
                sy = transformed[id][1] + dy
                if (sx, sy) != (x, y):
                    matched = False
                    break

            # ...then obtain ID=2026
            if matched and 2026 in transformed:
                x_coord = transformed[2026][0] + dx
                y_coord = transformed[2026][1] + dy
                break

    print(f"Part Two: {x_coord},{y_coord}")

# ----
partOne("input1.txt")
partTwo("input1.txt")