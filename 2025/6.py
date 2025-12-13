def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    raw_nums = [x[:-1] for x in lines]
    lines = [x.strip().split(" ") for x in lines]

    for i in range(len(lines)):
        lines[i] = [x for x in lines[i] if x != ""]

    ops = lines[-1]
    nums = lines[:-1]

    return {"ops": ops, "nums": nums, "raw_nums": raw_nums}


def solve1(ops, nums, **kwargs):
    ans = 0
    for i in range(len(ops)):
        n = []
        for j in range(len(nums)):
            n.append(nums[j][i])
        ans += eval(ops[i].join(n))
    return ans


def solve2(ops, raw_nums, **kwargs):
    transpose = []

    for i in range(len(raw_nums[0])):
        transpose.append([])
        for j in range(len(raw_nums[:-1])):
            transpose[i].append(raw_nums[j][i])

    transpose = ["".join(x).strip() for x in transpose]

    grouped = [[]]

    for n in transpose:
        if n == "":
            grouped.append([])
        else:
            grouped[-1].append(n)

    ans = 0
    for i in range(len(ops)):
        ans += eval(ops[i].join(grouped[i]))
    return ans