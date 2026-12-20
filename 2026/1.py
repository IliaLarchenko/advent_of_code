def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [int(x.strip()) for x in lines]

    return {"lines": lines}


def sort_by_count(lines):
    count = {}
    for i in lines:
        count[i] = count.get(i, 0) + 1

    return sorted([(v, k) for k, v in count.items()], reverse=True)


def solve1(lines, **kwargs):
    s = sort_by_count(lines)

    return s[0][1] * s[1][1] * s[2][1]


def solve2(lines, **kwargs):
    s = sort_by_count(lines)

    return s[-1][1] * s[-2][1] * s[-3][1]