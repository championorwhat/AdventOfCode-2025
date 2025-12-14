total = 0

with open("input_d3.txt") as f:
    for line in f:
        digits = list(map(int, line.strip()))
        best = 0

        for i in range(len(digits)):
            for j in range(i + 1, len(digits)):
                value = digits[i] * 10 + digits[j]
                if value > best:
                    best = value

        total += best

print(total)