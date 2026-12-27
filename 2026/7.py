from sympy import Eq, linsolve, symbols


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    graph = {}

    def init_node(node):
        if node not in graph:
            graph[node] = {"from": [], "between": []}

    for line in lines:
        node, location = line.split(" is ")
        init_node(node)

        if location.startswith("at"):
            x, y = location[3:].split(",")
            graph[node]["xy"] = (int(x), int(y))
        elif location.startswith("between"):
            a, b = location[8:].split(" and ")
            init_node(a)
            init_node(b)
            graph[node]["between"].append((a, b))
        else:
            diff, a = location.split(" from ")
            dx, dy = diff.split(",")
            init_node(a)
            graph[node]["from"].append((int(dx), int(dy), a))
            graph[a]["from"].append((-int(dx), -int(dy), node))

    return {"graph": graph}


def get_xy(graph, node, used=()):
    if "xy" in graph[node]:
        return graph[node]["xy"]
    if node in used:
        return None
    used = used + (node,)

    xy = None
    for node1, node2 in graph[node]["between"]:
        xy1, xy2 = get_xy(graph, node1, used), get_xy(graph, node2, used)
        if xy1 and xy2:
            xy = (xy1[0] + xy2[0]) // 2, (xy1[1] + xy2[1]) // 2
            break

    if xy is None:
        for dx, dy, node1 in graph[node]["from"]:
            xy1 = get_xy(graph, node1, used)
            if xy1:
                xy = xy1[0] + dx, xy1[1] + dy
                break

    if xy is not None:
        graph[node]["xy"] = xy
    return xy


def solve1(graph, **kwargs):
    return get_xy(graph, "SHOVEL")


def solve2(graph, **kwargs):
    xs = {n: symbols(f"{n}_x") for n in graph}
    ys = {n: symbols(f"{n}_y") for n in graph}

    equations = []
    for n, v in graph.items():
        if "xy" in v:
            equations.append(Eq(xs[n], v["xy"][0]))
            equations.append(Eq(ys[n], v["xy"][1]))

        for node1, node2 in v["between"]:
            equations.append(Eq(xs[node1] + xs[node2], 2 * xs[n]))
            equations.append(Eq(ys[node1] + ys[node2], 2 * ys[n]))

        for dx, dy, node1 in v["from"]:
            if n < node1:
                equations.append(Eq(xs[node1] + dx, xs[n]))
                equations.append(Eq(ys[node1] + dy, ys[n]))

    variables = list(xs.values()) + list(ys.values())
    solution = next(iter(linsolve(equations, variables)))
    values = dict(zip(variables, solution))

    return int(values[xs["X"]]), int(values[ys["X"]])