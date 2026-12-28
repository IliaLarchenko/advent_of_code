def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    commands = []
    for line in lines:
        sign, th = None, None
        if " if acc " in line:
            line, condition = line.split(" if acc ")
            sign, th = condition.split(" ")
            th = int(th)

        if " + " in line:
            commands.append(("+", int(line.split(" + ")[1]), sign, th))
        else:
            commands.append(("-", int(line.split(" = ")[1].split(" - ")[0]), sign, th))

    return {"commands": commands}


def solve1(commands, **kwargs):
    acc = 2026

    for op, n, sign, th in commands:
        if (sign == "<" and acc >= th) or (sign == ">" and acc <= th):
            continue
        acc = acc + n if op == "+" else n - acc

    return acc


def clip(intervals, low, high):
    return [(max(a, low), min(b, high)) for a, b in intervals if max(a, low) <= min(b, high)]


def merge(intervals):
    merged = []
    for a, b in sorted(intervals):
        if merged and a <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))

    return merged


def solve2(commands, **kwargs):
    inf = float("inf")
    intervals = [(2026, 2026)]

    for op, n, sign, th in commands[::-1]:
        if op == "+":
            changed = [(a - n, b - n) for a, b in intervals]
        else:
            changed = [(n - b, n - a) for a, b in intervals]

        if sign == "<":
            intervals = clip(changed, -inf, th - 1) + clip(intervals, th, inf)
        elif sign == ">":
            intervals = clip(changed, th + 1, inf) + clip(intervals, -inf, th)
        else:
            intervals = changed

        intervals = merge(intervals)

    return sum([b - a + 1 for a, b in intervals])