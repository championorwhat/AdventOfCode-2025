ranges = []

with open("input_d5.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            break
        lo, hi = map(int, line.split("-"))
        ranges.append((lo, hi))
ranges.sort()

merged = []
for lo, hi in ranges:
    if not merged or lo > merged[-1][1] + 1:
        merged.append([lo, hi])
    else:
        merged[-1][1] = max(merged[-1][1], hi)
total = 0
for lo, hi in merged:
    total += hi - lo + 1

print(total)