import re
import pulp

def parse_machine(line):
    targets = list(map(int, re.search(r"\{([^}]+)\}", line).group(1).split(",")))
    buttons = []
    for group in re.findall(r"\((.*?)\)", line):
        vec = [0]*len(targets)
        for idx in map(int, group.split(",")):
            vec[idx] = 1
        buttons.append(vec)
    return targets, buttons

total = 0

with open("input_d10.txt") as f:
    for line in f:
        if not line.strip():
            continue

        target, buttons = parse_machine(line)
        m = len(buttons)
        k = len(target)
        prob = pulp.LpProblem("Machine", pulp.LpMinimize)

        x = [pulp.LpVariable(f"x{i}", lowBound=0, cat="Integer") for i in range(m)]
        prob += pulp.lpSum(x)
        for i in range(k):
            prob += pulp.lpSum(buttons[j][i] * x[j] for j in range(m)) == target[i]
        prob.solve(pulp.PULP_CBC_CMD(msg=False))
        total += int(pulp.value(prob.objective))

print(total)