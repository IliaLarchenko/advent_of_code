def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]
    ranges = [x.split("-") for x in lines[0].split(",")]
    ranges = [(int(x[0]), int(x[1])) for x in ranges]

    return {"ranges": ranges}


def find_invalid(start, end):
    ans = 0
    for n in range(len(str(start)), len(str(end)) + 1):
        if n % 2 == 1:
            continue
        first = max(start // (10 ** (n // 2)), 10 ** (n // 2 - 1))
        while first * (10 ** (n // 2) + 1) <= end and len(str(first)) == n // 2:
            if first * (10 ** (n // 2) + 1) >= start:
                ans += first * (10 ** (n // 2) + 1)
            first += 1

    return ans


def solve1(ranges, **kwargs):
    ans = 0
    for r in ranges:
        ans += find_invalid(*r)

    return ans


def find_invalid2(start, end):
    nums = set()
    for n in range(len(str(start)), len(str(end)) + 1):
        for p in range(2, n + 1):
            if n % p != 0:
                continue
            first = max(start // (10 ** ((n // p) * (p - 1))), 10 ** (n // p - 1))
            while int(str(first) * p) <= end and len(str(first)) == n // p:
                if int(str(first) * p) >= start:
                    nums.add(int(str(first) * p))
                first += 1

    return sum(nums)


def solve2(ranges, **kwargs):
    ans = 0
    for r in ranges:
        ans += find_invalid2(*r)
    ans

    return ans