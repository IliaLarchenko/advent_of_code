def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    return {"lines": lines}


def compute_joltage(batteries):
    first = "0"
    first_i = len(batteries) - 2
    i = first_i
    while i >= 0:
        if batteries[i] >= first:
            first = batteries[i]
            first_i = i
        i -= 1

    second = max(batteries[first_i + 1 :])

    return int(first + second)


def solve1(lines, **kwargs):
    return sum([compute_joltage(batteries) for batteries in lines])


def compute_joltage_n(batteries, n):
    nums = []
    left_i = -1

    for k in range(n):
        f = "0"
        i = len(batteries) - (n - k)

        while i > left_i:
            if batteries[i] >= f:
                f = batteries[i]
                last_i = i
            i -= 1
        left_i = last_i
        nums.append(f)

    return int("".join(nums))


def solve2(lines, **kwargs):
    return sum([compute_joltage_n(batteries, 12) for batteries in lines])