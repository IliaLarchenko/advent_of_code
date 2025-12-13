from collections import deque
import numpy as np
from scipy.optimize import milp, LinearConstraint


def prepare_data(file="input.txt"):
    with open(file) as f:
        lines = f.readlines()
    targets = []
    wiring = []
    joltage = []
    for line in lines:
        t, x = line.strip()[1:-1].split("] ")
        targets.append(t)
        w, j = x.split(" {")
        w = [[int(y) for y in x[1:-1].split(",")] for x in w.split(" ")]
        wiring.append(w)
        j = [int(x) for x in j.split(",")]
        joltage.append(j)

    targets, wiring, joltage

    return {"targets": targets, "wiring": wiring, "joltage": joltage}


def solve1(targets, wiring, **kwargs):
    ans = 0

    for i in range(len(targets)):
        t = targets[i]
        state = ["."] * len(t)
        visited = set(["".join(state)])

        states = deque([(0, state)])

        found = t in visited

        while len(states) > 0 and not found:
            n, state = states.popleft()
            for w in wiring[i]:
                new_state = state.copy()
                for j in w:
                    new_state[j] = "." if new_state[j] == "#" else "#"
                s = "".join(new_state)
                if s == t:
                    found = True
                    ans += n + 1
                    break
                if s in visited:
                    continue
                visited.add(s)
                states.append((n + 1, new_state))

    return ans


def solve2(wiring, joltage, **kwargs):
    ans = 0

    for i in range(len(joltage)):
        b = np.array(joltage[i])
        wires = wiring[i]
        c = np.ones(len(wires))
        A = np.zeros((len(b), len(wires)))

        for j, w in enumerate(wires):
            for n in w:
                A[n, j] = 1

        integrality = np.ones_like(c)
        constraints = LinearConstraint(A, b, b)

        res = milp(c=c, constraints=constraints, integrality=integrality)

        ans_cont = round(sum(res.x))
        ans += ans_cont

    return ans