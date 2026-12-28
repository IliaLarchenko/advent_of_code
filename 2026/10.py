DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    mazes = [[]]
    for line in lines:
        if len(line) == 0:
            mazes.append([])
        else:
            mazes[-1].append(line)

    return {"mazes": mazes}


def parse_maze(maze):
    robots = []
    front = set()

    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if maze[i][j] == "@":
                robots.append((i, j))
            if maze[i][j] == "S":
                front.add((i, j))

    dists = {}
    d = 0
    while len(front) > 0:
        for position in front:
            dists[position] = d

        new_front = set()
        for i, j in front:
            for di, dj in DIRECTIONS:
                if maze[i + di][j + dj] != "#" and (i + di, j + dj) not in dists:
                    new_front.add((i + di, j + dj))
        front = new_front
        d += 1

    return tuple(robots), dists


def solve1(mazes, **kwargs):
    ans = 1
    for maze in mazes:
        robots, dists = parse_maze(maze)
        ans *= sum([dists[robot] for robot in robots])

    return ans


def min_moves(robots, dists):
    n = max([dists[p] for p in robots])
    front = {n: {(robots, 0)}}
    visited = set()

    while True:
        while len(front.get(n, [])) > 0:
            positions, d = front[n].pop()
            if positions in visited:
                continue
            visited.add(positions)

            if n == d:
                return d

            for di, dj in DIRECTIONS:
                new_positions = tuple([(i + di, j + dj) if (i + di, j + dj) in dists else (i, j) for i, j in positions])
                if new_positions not in visited:
                    min_dist = max([dists[p] for p in new_positions]) + d + 1
                    if min_dist not in front:
                        front[min_dist] = set()
                    front[min_dist].add((new_positions, d + 1))
        n += 1


def solve2(mazes, **kwargs):
    ans = 1
    for maze in mazes:
        ans *= min_moves(*parse_maze(maze))

    return ans