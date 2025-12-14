with open("input_d5.txt") as f:
    content = f.read().strip().split("\n\n")
ranges = []
for line in content[0].splitlines():
    lo, hi = map(int, line.split("-"))
    ranges.append((lo, hi))

ingredients = list(map(int, content[1].splitlines()))

def is_fresh(x):
    for lo, hi in ranges:
        if lo <= x <= hi:
            return True
    return False

count = 0
for x in ingredients:
    if is_fresh(x):
        count += 1

print(count)