def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    return {"lines": lines}


def solve1(lines, **kwargs):
    i = 50
    p = 0

    for line in lines:
        if line:
            i += int(line[1:]) * (1 if line[0] == "R" else -1)
            i %= 100
            p += i == 0

    return p


def solve2(lines, **kwargs):
    i = 50
    p = 0

    for line in lines:
        if line:
            new_i = i + int(line[1:]) * (1 if line[0] == "R" else -1)

            if new_i > 0:
                p += new_i // 100
            elif new_i == 0:
                p += 1
            else:
                p += (-new_i // 100) + 1
                p -= i == 0

            i = new_i % 100

    return p