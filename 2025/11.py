def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()

    lines = [line.strip() for line in lines]
    devices = {}

    for line in lines:
        k, v = line.split(":")
        vs = v.strip().split()
        devices[k] = vs

    return {"devices": devices}


def get_num(now, end, devices, memo):
    if (now, end) in memo:
        return memo[(now, end)]

    if now == end:
        return 1

    if now == "out":
        return 0

    ans = 0
    for n in devices[now]:
        ans += get_num(n, end, devices, memo)

    memo[(now, end)] = ans
    return ans


def solve1(devices, **kwargs):
    return get_num("you", "out", devices, {})


def solve2(devices, **kwargs):
    memo = {}
    first = (
        get_num("svr", "fft", devices, memo)
        * get_num("fft", "dac", devices, memo)
        * get_num("dac", "out", devices, memo)
    )
    second = (
        get_num("svr", "dac", devices, memo)
        * get_num("dac", "fft", devices, memo)
        * get_num("fft", "out", devices, memo)
    )
    return first + second