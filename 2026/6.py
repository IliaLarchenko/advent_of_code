def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    connections = {}
    for line in lines:
        a, l = line.split("-")
        if a not in connections:
            connections[a] = set()
        for b in l.split(","):
            if b not in connections:
                connections[b] = set()
            connections[a].add(b)
            connections[b].add(a)

    return {"connections": connections}


def solve1(connections, **kwargs):
    while len(connections) > 1:
        edge = [k for k, v in connections.items() if len(v) < 4]

        for k in edge:
            for n in connections[k]:
                connections[n].remove(k)
            connections.pop(k)

    return connections.popitem()[0]


def get_dist(a, bs, connections):
    ans = [-1] * len(bs)
    d = 0
    seen = set()
    nodes = {a}
    while min(ans) < 0:
        d += 1
        new_nodes = set()
        for n in nodes:
            for k in connections[n]:
                if k not in seen and k not in new_nodes:
                    new_nodes.add(k)
            seen.add(n)
        nodes = new_nodes
        for i, b in enumerate(bs):
            if b in nodes:
                ans[i] = d
    return ans


def find_candidates(node, known, connections):
    dist = get_dist(node, [k[0] for k in known], connections)
    xs = [k[1] for k in known]
    ys = [k[2] for k in known]

    candidates = []
    for x in range(max(xs) - max(dist), min(xs) + max(dist) + 1):
        for y in range(max(ys) - max(dist), min(ys) + max(dist) + 1):
            if all([abs(k[1] - x) + abs(k[2] - y) == dist[i] for i, k in enumerate(known)]):
                candidates.append((x, y))

    return candidates


def solve2(connections, **kwargs):
    known = [("1", 47, 30), ("2", 29, 59), ("3", 56, 35)]
    target = "2026"

    # Locate more nodes until there is only one possible position of the target
    for node in connections.keys():
        candidates = find_candidates(target, known, connections)
        if len(candidates) == 1:
            return candidates[0]

        if node not in [k[0] for k in known] and node != target:
            candidates = find_candidates(node, known, connections)
            if len(candidates) == 1:
                known.append((node, *candidates[0]))
