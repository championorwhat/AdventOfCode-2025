pos = 50
count = 0

with open("input_d1_p1.txt") as f:
    for line in f:
        line = line.strip()
        direction = line[0]
        steps = int(line[1:])

        for _ in range(steps):
            if direction == "L":
                pos = (pos - 1) % 100
            else:
                pos = (pos + 1) % 100

            if pos == 0:
                count += 1

print(count)