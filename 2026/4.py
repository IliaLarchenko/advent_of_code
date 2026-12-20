def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    return {"lines": lines}


def find_period(bar):
    l = 1
    while l < len(bar):
        found = True
        for i in range(l):
            c = set(bar[i::l])
            if len(c) > 2 or (len(c) > 1 and "?" not in c):
                found = False
                break
        if found:
            break
        l += 1

    return l


def solve1(lines, **kwargs):
    return sum([find_period(bar) for bar in lines])


def solve2(lines, **kwargs):
    return find_period("".join(lines))