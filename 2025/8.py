def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [[int(y) for y in x.strip().split(",")] for x in lines]

    circ = {i: i for i in range(len(lines))}
    dist = []
    for i in range(len(circ) - 1):
        for j in range(i + 1, len(circ)):
            dist.append([sum((lines[i][k] - lines[j][k]) ** 2 for k in range(3)), (i, j)])
    dist.sort()

    return {"lines": lines, "dist": dist, "circ": circ}


def solve1(lines, dist, circ, steps=1000, **kwargs):
    for _, (i, j) in dist[:steps]:
        m = min(circ[i], circ[j])
        a, b = circ[i], circ[j]

        # Inefficient but fast anyways
        for k, v in circ.items():
            if v == a or v == b:
                circ[k] = m

    counter = {}
    for i in circ.values():
        counter[i] = counter.get(i, 0) + 1

    ans = 1
    for n in sorted(counter.values(), reverse=True)[:3]:
        ans *= n

    return ans


def solve2(lines, dist, circ, **kwargs):
    clusters = len(set(circ.values()))
    step = 0
    while clusters > 1:
        i, j = dist[step][1]

        if circ[i] != circ[j]:
            min_v = min(circ[i], circ[j])
            max_v = max(circ[i], circ[j])

            # Inefficient but fast
            for k, v in circ.items():
                if v == max_v:
                    circ[k] = min_v
            clusters -= 1
        step += 1

    return lines[i][0] * lines[j][0]