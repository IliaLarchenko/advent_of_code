from heapq import heappop, heappush

MOVES = {"l": (0, -1, "r"), "t": (-1, 0, "b"), "r": (0, 1, "l"), "b": (1, 0, "t")}


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [x.strip() for x in lines]

    rooms = {}
    for line in lines:
        if "Room" in line:
            name = line.split(chr(34))[1]
            rooms[name] = {"rec": [], "mundane": []}
            key = "rec"
        elif line == "":
            if rooms[name]["rec"]:
                key = "mundane"
        else:
            rooms[name][key].append(line)

    return {"rooms": rooms}


def get_doors(n):
    return {"l": (n // 2, 0), "t": (0, n // 2), "r": (n // 2, n - 1), "b": (n - 1, n // 2)}


def get_mundane_dists(maze):
    n = len(maze)
    doors = get_doors(n)
    dists = {}

    for side, start in doors.items():
        seen = {start: 1}
        front = [start]
        while len(front) > 0:
            new_front = []
            for i, j in front:
                for di, dj, _ in MOVES.values():
                    new = (i + di, j + dj)
                    if 0 <= new[0] < n and 0 <= new[1] < n and maze[new[0]][new[1]] == "." and new not in seen:
                        seen[new] = seen[(i, j)] + 1
                        new_front.append(new)
            front = new_front

        for side2, door in doors.items():
            if side2 != side and door in seen:
                dists[(side, side2)] = seen[door]

    return dists


def get_recursive_dists(rec, room_dists):
    n = len(rec)
    doors = get_doors(n)
    dists = {}

    for side, (i0, j0) in doors.items():
        best = {(i0, j0, side): 0}
        heap = [(0, i0, j0, side)]
        while len(heap) > 0:
            d, i, j, side1 = heappop(heap)
            if d > best[(i, j, side1)]:
                continue
            for (a, side2), dd in room_dists[rec[i][j]].items():
                if a != side1:
                    continue
                if (i, j) == doors[side2]:
                    if side2 != side and d + dd < dists.get((side, side2), float("inf")):
                        dists[(side, side2)] = d + dd
                    continue
                di, dj, side3 = MOVES[side2]
                new = (i + di, j + dj, side3)
                if d + dd < best.get(new, float("inf")):
                    best[new] = d + dd
                    heappush(heap, (d + dd, *new))

    return dists


def solve1(rooms, **kwargs):
    # Assumes that on every level a room is passable only through the middle of each side
    dists = {name: get_mundane_dists(room["mundane"]) for name, room in rooms.items()}

    for _ in range(9):
        dists = {name: get_recursive_dists(room["rec"], dists) for name, room in rooms.items()}

    return dists["T"][("l", "r")] - 1