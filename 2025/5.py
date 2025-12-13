def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip().split("-") for x in lines]

    i = 0
    ranges = []

    while len(lines[i]) == 2:
        ranges.append([int(x) for x in lines[i]])
        i += 1

    ids = [int(x[0]) for x in lines[i + 1 :]]

    # Merge ranges
    ranges.sort()
    i = 0

    while i < len(ranges) - 1:
        if ranges[i][1] >= ranges[i + 1][0] - 1:
            ranges[i][1] = max(ranges[i][1], ranges[i + 1][1])
            ranges.pop(i + 1)
        else:
            i += 1
    ranges

    return {"ranges": ranges, "ids": ids}


def solve1(ranges, ids, **kwargs):
    ans = 0

    for i in ids:
        # Fast enough without binary search
        for r in ranges:
            if r[0] <= i <= r[1]:
                ans += 1
                break

    return ans


def solve2(ranges, **kwargs):
    ans = 0
    for r in ranges:
        ans += r[1] - r[0] + 1
    return ans