reds = []
with open("input_d9.txt") as f:
    for line in f:
        x, y = map(int, line.strip().split(","))
        reds.append((x, y))

red_set = set(reds)
n = len(reds)
h_edges = set() 
v_edges = set() 

for i in range(n):
    x1, y1 = reds[i]
    x2, y2 = reds[(i + 1) % n]
    if y1 == y2:
        x1, x2 = sorted((x1, x2))
        h_edges.add((y1, x1, x2))
    else:
        y1, y2 = sorted((y1, y2))
        v_edges.add((x1, y1, y2))

def inside_polygon(px, py):
    cnt = 0
    for x, y1, y2 in v_edges:
        if px < x and y1 <= py < y2:
            cnt ^= 1
    return cnt == 1

def rectangle_valid(x1, y1, x2, y2):
    xmin, xmax = sorted((x1, x2))
    ymin, ymax = sorted((y1, y2))

    if not all(inside_polygon(x, y) or (x, y) in red_set
               for x, y in ((xmin, ymin), (xmin, ymax), (xmax, ymin), (xmax, ymax))):
        return False
    for y, hx1, hx2 in h_edges:
        if ymin < y < ymax and hx1 < xmax and hx2 > xmin:
            return False
    for x, vy1, vy2 in v_edges:
        if xmin < x < xmax and vy1 < ymax and vy2 > ymin:
            return False

    return True

max_area = 0

for i in range(n):
    x1, y1 = reds[i]
    for j in range(i + 1, n):
        x2, y2 = reds[j]
        if x1 == x2 or y1 == y2:
            continue

        area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
        if area <= max_area:
            continue

        if rectangle_valid(x1, y1, x2, y2):
            max_area = area

print(max_area)