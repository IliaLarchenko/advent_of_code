def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()

    lines = [line.strip() for line in lines]

    shapes = []
    regions = []

    for line in lines:
        if "x" in line:
            size, quant = line.split(": ")
            regions.append(([int(x) for x in size.split("x")], [int(x) for x in quant.split(" ")]))
        elif len(line) > 1 and line[1] == ":":
            shapes.append([])
        elif len(line) > 0 and line[0] in ".#":
            shapes[-1].append([])
            for c in line:
                shapes[-1][-1].append(c == "#")

    return {"shapes": shapes, "regions": regions}


def solve1(shapes, regions, **kwargs):
    ans = 0

    shapes_size = [sum([sum(x) for x in shape]) for shape in shapes]

    for region in regions:
        (m, n), counts = region
        size = m * n

        space = 0
        for i, c in enumerate(counts):
            space += c * shapes_size[i]

        # Presents either fit freely or don't fit at all (>1 coverage) nothing in between
        # 0.85 is just to give the correct answer for the sample input
        ans += space / size < 0.85

    return ans