from math import isqrt


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    seed, start, length = [x.strip().split(": ")[1] for x in lines[:3]]

    return {"seed": seed, "start": int(start), "length": int(length)}


def get_k(n, seed):
    while n > len(seed):
        m = n - len(seed)
        k = (isqrt(8 * m + 1) - 1) // 2
        if k * (k + 1) // 2 < m:
            k += 1
        n = k + k * (k + 1) // 2 - m

    return n


def get_password(seed, start, length):
    return "".join([seed[get_k(n, seed) - 1] for n in range(start, start + length)])


def solve1(seed, start, length, **kwargs):
    return get_password(seed, start, length)


def solve2(seed, start, length, **kwargs):
    return get_password(seed, start + 100000000000000, length)