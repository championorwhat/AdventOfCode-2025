from functools import lru_cache
graph = {}
with open("input_d11.txt") as f:
    for line in f:
        if not line.strip():
            continue
        src, rest = line.strip().split(":")
        graph[src] = rest.strip().split()

@lru_cache(None)
def count_paths(node):
    if node == "out":
        return 1
    if node not in graph:
        return 0

    total = 0
    for nxt in graph[node]:
        total += count_paths(nxt)
    return total

print(count_paths("you"))