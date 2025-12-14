total = 0

with open("input_d3.txt") as f:
    for line in f:
        digits = list(line.strip())
        n = len(digits)
        drop = n - 12

        stack = []

        for d in digits:
            while stack and drop > 0 and stack[-1] < d:
                stack.pop()
                drop -= 1
            stack.append(d)
        stack = stack[:12]

        total += int("".join(stack))

print(total)