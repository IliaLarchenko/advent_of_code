def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    return {"lines": lines}


def solve1(lines, **kwargs):
    ans = 0
    for n in range(1, min(len(lines), len(lines[0]))):
        for i in range(0, len(lines) - n):
            for j in range(0, len(lines[0]) - n):
                if (
                    lines[i][j] == "#"
                    and lines[i + n][j] == "#"
                    and lines[i + n][j + n] == "#"
                    and lines[i][j + n] == "#"
                ):
                    ans += 1

    return ans


def solve2(lines, **kwargs):
    ans = 0
    for n in range(1, min(len(lines), len(lines[0]))):
        for i in range(0, len(lines) - n):
            for j in range(0, len(lines[0]) - n):
                for r in range(n):
                    if (
                        lines[i][j + r] == "#"
                        and lines[i + n - r][j] == "#"
                        and lines[i + n][j + n - r] == "#"
                        and lines[i + r][j + n] == "#"
                    ):
                        ans += 1

    return ans