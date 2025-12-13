def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [[int(y) for y in x.strip().split(",")] for x in lines]

    return {"lines": lines}


def solve1(lines, **kwargs):
    ans = 0
    for i, (x1, y1) in enumerate(lines[:-1]):
        for x2, y2 in lines[i + 1 :]:
            ans = max(ans, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
    return ans


def solve2(lines, **kwargs):
    border = set()

    x0, y0 = lines[-1]
    for x, y in lines + [[x0, y0]]:
        border.add((x, y))
        if x == x0:
            for y1 in range(min(y, y0) + 1, max(y, y0)):
                border.add((x, y1))
        else:
            for x1 in range(min(x, x0) + 1, max(x, x0)):
                border.add((x1, y))
        x0, y0 = x, y

    # Just check if the boarder is inside the rectangle
    # It is not universal solution but works for the problem input

    ans = 0
    for i, (x1, y1) in enumerate(lines[:-1]):
        for x2, y2 in lines[i + 1 :]:
            if (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1) > ans:
                fit = True
                for x, y in border:
                    if min(x1, x2) < x < max(x1, x2) and min(y1, y2) < y < max(y1, y2):
                        fit = False
                        break
                if fit:
                    ans = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
    return ans