lines = [line.rstrip("\n") for line in open("input_d6.txt")]
width = max(len(line) for line in lines)
lines = [line.ljust(width) for line in lines]
height = len(lines)

total = 0
col = 0

while col < width:
    if all(lines[row][col] == ' ' for row in range(height)):
        col += 1
        continue
    start = col
    while col < width and not all(lines[row][col] == ' ' for row in range(height)):
        col += 1
    end = col
    block = [lines[row][start:end] for row in range(height)]

    numbers = []
    op = None
    for row in reversed(block):
        s = row.strip()
        if not s:
            continue
        if s in ('+', '*'):
            op = s
        else:
            numbers.append(int(s))
    if op == '+':
        value = sum(numbers)
    else:
        value = 1
        for x in numbers:
            value *= x
    total += value
print(total)