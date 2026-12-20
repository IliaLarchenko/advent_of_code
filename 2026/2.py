def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()

    program = [x for x in lines[0].strip()]
    wp = ["r", "o", "y", "g", "b", "v"]

    return {"program": program, "wp": wp}


def run_program(program, wp):
    i = 0
    for w in program:
        i += 1
        while wp[i % len(wp)] != w:
            i += 1

    return i


def solve1(program, wp, **kwargs):
    return run_program(program, wp)


def solve2(program, wp, **kwargs):
    count = {}
    for w in program:
        count[w] = count.get(w, 0) + 1

    program2 = ""
    for w in wp[0:1] + wp[1:][::-1]:
        program2 += w * count.get(w, 0)

    return run_program(program2, wp)