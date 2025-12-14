ranges = []

with open("input_d2.txt") as f:
    for part in f.read().strip().split(","):
        a, b = map(int, part.split("-"))
        ranges.append((a, b))

def in_any_range(x):
    for lo, hi in ranges:
        if lo <= x <= hi:
            return True
    return False

total = 0
max_hi = max(b for _, b in ranges)
max_len = len(str(max_hi))

for half_len in range(1, max_len // 2 + 1):
    start = 10 ** (half_len - 1)
    end = 10 ** half_len
    for i in range(start, end):
        s = str(i)
        x = int(s + s)
        if x > max_hi:
            break
        if in_any_range(x):
            total += x

print(total)