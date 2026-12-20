def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()

    buttons = lines[0].strip().split(" ")

    return {"buttons": buttons}


def press(button, num):
    if "oct" in button:
        return int(str(oct(num))[2:])

    if "bksp" in button:
        return num // 10

    if "*" in button:
        return num * int(button[2:-1])

    if "/" in button:
        return num // int(button[2:-1])

    if "->" in button:
        a = button[1]
        b = button[-2]
        return int(str(num).replace(a, b))

    if num == 0:
        return int(button[1:-1])
    a = button[1:-1]
    return num * 10 ** (len(a)) + int(a)


def solve1(buttons, **kwargs):
    nums = {0}
    rounds = 3

    for _ in range(rounds):
        new_nums = set()
        for n in nums:
            for b in buttons:
                new_nums.add(press(b, n))
        nums = new_nums

    return sum(nums)


def solve2(buttons, **kwargs):
    nums = set()
    new_nums = {0}

    while len(new_nums) > 0:
        n = new_nums.pop()
        nums.add(n)

        for b in buttons:
            new = press(b, n)
            if new < 10000 and new not in nums:
                new_nums.add(new)

    return sum(nums)