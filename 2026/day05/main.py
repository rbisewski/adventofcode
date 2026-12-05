def partOne(filename):
    from itertools import product

    buttons = []
    with open(filename) as fh:
        for line in fh:
            buttons = line.replace("[","").replace("]","").split(" ")

    distinct = ["0"]
    # can press 1 or 2 or 3 buttons
    for count in range(1, 4):
        for commands in product(buttons, repeat=count):
            subtotal = "0"
            for c in commands:
                if c == 'bksp':
                    subtotal = subtotal[:-1]
                    if subtotal == "":
                        subtotal = "0"

                elif c == 'oct':
                    subtotal = oct(int(subtotal))[2:]

                elif '->' in c:
                    pieces = c.replace("-","").replace(">"," ").split()
                    subtotal = str(int(subtotal.replace(pieces[0], pieces[1])))

                elif '*' in c:
                    value = int(c.replace("*",""))
                    subtotal = f"{int(subtotal) * value}"

                elif '/' in c:
                    value = int(c.replace("/",""))
                    subtotal = f"{int(subtotal) // value}"

                else:
                    subtotal = str(int(subtotal + c))

            if subtotal not in distinct:
                distinct.append(subtotal)

    total = 0
    for d in distinct:
        total += int(d)

    print(f"Part One: {total}")

def partTwo(filename):
    buttons = []
    with open(filename) as fh:
        for line in fh:
            buttons = line.replace("[","").replace("]","").split(" ")

    sums = {"0"}
    # can press unlimited buttons
    # key trick is to stop once the latest matches the previous
    # but I'm too lazy to add logic so can just pick an arbitarily big number
    for count in range(1, 100):
        found_this_round = set()

        for sum in sums:
            for c in buttons:
                new_sum = sum

                if c == "bksp":
                    new_sum = new_sum[:-1]
                    if new_sum == "":
                        new_sum = "0"

                elif c == "oct":
                    result = oct(int(new_sum))[2:]
                    if len(result) < 5:
                        new_sum = result

                elif "->" in c:
                    pieces = c.split("->")
                    result = str(int(new_sum.replace(pieces[0], pieces[1])))
                    if len(result) < 5:
                        new_sum = result

                elif "*" in c:
                    value = int(c[1:])
                    result = f"{int(new_sum) * value}"
                    if len(result) < 5:
                        new_sum = result

                elif "/" in c:
                    value = int(c[1:])
                    new_sum = f"{int(new_sum) // value}"

                else:
                    result = str(int(new_sum + c))
                    if len(result) < 5:
                        new_sum = result

                found_this_round.add(new_sum)

        # since using set, can do an in-place union to merge without creating duplicates
        sums |= found_this_round

    total = 0
    for sum in list(sums):
        total += int(sum)

    print(f"Part Two: {total}")

# ----
partOne("input1.txt")
partTwo("input1.txt")