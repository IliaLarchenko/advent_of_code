def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [list(x.strip()) for x in lines]

    return {"lines": lines}


def count_adj(i, j, lines):
    c = 0
    for i0 in range(max(0, i - 1), min(i + 2, len(lines))):
        for j0 in range(max(0, j - 1), min(j + 2, len(lines[0]))):
            c += lines[i0][j0] == "@"
    return c


def solve1(lines, **kwargs):
    ans = 0
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            if lines[i][j] == "@" and count_adj(i, j, lines) <= 4:
                ans += 1
    return ans


def solve2(lines, **kwargs):
    ans = 0

    changed = True
    while changed:
        changed = False
        # Can be optimized more but it already works pretty fast
        for i in range(len(lines)):
            for j in range(len(lines[0])):
                if lines[i][j] == "@" and count_adj(i, j, lines) <= 4:
                    ans += 1
                    lines[i][j] = "."
                    changed = True
    return ans