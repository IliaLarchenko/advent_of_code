COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
PIPES = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "F": [(1, 0), (0, 1)],
    "7": [(1, 0), (0, -1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
}


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    board = {}
    for i in range(len(lines)):
        for j in range(len(lines[0])):
            board[(i, j)] = lines[i][j]

    return {"board": board}


def get_options(board, i, j):
    options = set(PIPES)
    for di, dj in [(0, 1), (0, -1), (-1, 0), (1, 0)]:
        c = board.get((i + di, j + dj), "#")
        if c != ".":
            connected = c != "#" and (-di, -dj) in PIPES[c]
            options = {o for o in options if ((di, dj) in PIPES[o]) == connected}

    return options


def fill_forced(board):
    changed = True
    while changed:
        changed = False
        for (i, j), c in board.items():
            if c == ".":
                options = get_options(board, i, j)
                if len(options) == 1:
                    board[(i, j)] = options.pop()
                    changed = True


def get_score(board):
    return sum([(i + 1 + j * 1000) * COST[c] for (i, j), c in board.items() if c in COST])


def solve1(board, **kwargs):
    fill_forced(board)

    return get_score(board)


def get_blocks(board):
    blocks = []
    seen = set()
    for k, v in board.items():
        if v == "." and k not in seen:
            block = [k]
            seen.add(k)
            for i, j in block:
                for di, dj in [(0, 1), (0, -1), (-1, 0), (1, 0)]:
                    new = (i + di, j + dj)
                    if board.get(new, "#") == "." and new not in seen:
                        block.append(new)
                        seen.add(new)
            blocks.append(block)

    return blocks


def check_loop(board, block, n):
    for start in block:
        prev = start
        di, dj = PIPES[board[start]][0]
        current = (start[0] + di, start[1] + dj)
        steps = 1

        while board[current] != "." and current != start:
            for di, dj in PIPES[board[current]]:
                if (current[0] + di, current[1] + dj) != prev:
                    prev, current = current, (current[0] + di, current[1] + dj)
                    break
            steps += 1

        if current == start and steps != n:
            return False

    return True


def get_fillings(board, block, n, i=0):
    if i == len(block):
        return [""] if check_loop(board, block, n) else []

    fillings = []
    for option in get_options(board, *block[i]):
        board[block[i]] = option
        fillings += [option + f for f in get_fillings(board, block, n, i + 1)]
        board[block[i]] = "."

    return fillings


def solve2(board, **kwargs):
    fill_forced(board)
    n = len([c for c in board.values() if c != "#"])

    changed = True
    while changed:
        changed = False
        for block in get_blocks(board):
            fillings = get_fillings(board, block, n)
            if len(fillings) == 1:
                for k, c in zip(block, fillings[0]):
                    board[k] = c
                changed = True

    return get_score(board)