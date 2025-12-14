pos = 50
count = 0

with open("input_d1_p1.txt") as f:
    for line in f:
        line = line.strip()
        direction = line[0]
        value = int(line[1:])

        if direction == "L":
            pos = (pos - value) % 100
        else:
            pos = (pos + value) % 100

        if pos == 0:
            count += 1

print(count)