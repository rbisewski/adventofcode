def partOne(filename):
    barcodes = []
    with open(filename) as fh:
        for line in fh:
            barcodes.append(line.strip())

    total = 0
    for bc in barcodes:
        # try each instruction length, shortest first
        for length in range(1, len(bc) + 1):
            # each position in the barcode is printed by instruction (position % length)
            instructions = ["?"] * length
            fits = True
            for position, colour in enumerate(bc):
                if colour == "?":
                    continue
                slot = position % length
                if instructions[slot] == "?":
                    instructions[slot] = colour
                elif instructions[slot] != colour:
                    fits = False
                    break

            if fits:
                total += length
                break

    print(f"Part One: {total}")

def partTwo(filename):
    barcode = ""
    with open(filename) as fh:
        for line in fh:
            barcode += line.strip()

    total = 0

    barcodes = [barcode]
    for bc in barcodes:
        # try each instruction length, shortest first
        for length in range(1, len(bc) + 1):
            # each position in the barcode is printed by instruction (position % length)
            instructions = ["?"] * length
            fits = True
            for position, colour in enumerate(bc):
                if colour == "?":
                    continue
                slot = position % length
                if instructions[slot] == "?":
                    instructions[slot] = colour
                elif instructions[slot] != colour:
                    fits = False
                    break

            if fits:
                total += length
                break

    print(f"Part Two: {total}")

# ----
partOne("input1.txt")
partTwo("input1.txt")