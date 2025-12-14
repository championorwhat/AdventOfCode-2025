import re
from itertools import combinations

def parse_machine(line):
    diagram = re.search(r"\[([.#]+)\]", line).group(1)
    n = len(diagram)
    target = 0
    for i, c in enumerate(diagram):
        if c == '#':
            target |= (1 << i)

    buttons = []
    for group in re.findall(r"\((.*?)\)", line):
        mask = 0
        for idx in map(int, group.split(",")):
            mask |= (1 << idx)
        buttons.append(mask)

    return target, buttons

def min_presses(target, buttons):
    m = len(buttons)
    best = float("inf")

    for k in range(m + 1):
        for combo in combinations(range(m), k):
            state = 0
            for i in combo:
                state ^= buttons[i]
            if state == target:
                return k
    return best
total = 0
with open("input_d10.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        target, buttons = parse_machine(line)
        total += min_presses(target, buttons)

print(total)