def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    lines = [list(x.strip()) for x in lines]

    return {"lines": lines}


def solve1(lines, **kwargs):
    curr_line = [i for i in range(len(lines[0])) if lines[0][i] == "S"]

    ans = 0
    # Straightforward iteration works fine here
    for i in range(1, len(lines)):
        new_line = set()
        for j in curr_line:
            if lines[i][j] == ".":
                new_line.add(j)
            elif lines[i][j] == "^":
                if j - 1 >= 0:
                    new_line.add(j - 1)
                if j + 1 < len(lines[i]):
                    new_line.add(j + 1)
                ans += 1
        curr_line = new_line

    return ans


def solve2(lines, **kwargs):
    curr_line = {i: 1 for i in range(len(lines[0])) if lines[0][i] == "S"}

    ans = 0
    for i in range(1, len(lines)):
        new_line = {}
        for j, n in curr_line.items():
            if lines[i][j] == ".":
                new_line[j] = new_line.get(j, 0) + n
            elif lines[i][j] == "^":
                if j - 1 >= 0:
                    new_line[j - 1] = new_line.get(j - 1, 0) + n
                if j + 1 < len(lines[i]):
                    new_line[j + 1] = new_line.get(j + 1, 0) + n
        curr_line = new_line
    ans = sum(curr_line.values())

    return ans