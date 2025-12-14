points = []
with open("input_d8.txt") as f:
    for line in f:
        x, y, z = map(int, line.strip().split(","))
        points.append((x, y, z))

n = len(points)

parent = list(range(n))
size = [1] * n
components = n

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b):
    global components
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    if size[ra] < size[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    size[ra] += size[rb]
    components -= 1
    return True
pairs = []
for i in range(n):
    x1, y1, z1 = points[i]
    for j in range(i + 1, n):
        x2, y2, z2 = points[j]
        d2 = (x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2
        pairs.append((d2, i, j))
pairs.sort()

last_edge = None
for _, i, j in pairs:
    if union(i, j):
        last_edge = (i, j)
        if components == 1:
            break
i, j = last_edge
result = points[i][0] * points[j][0]
print(result)