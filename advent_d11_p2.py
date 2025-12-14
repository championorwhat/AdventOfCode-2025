from functools import lru_cache
graph = {}

with open("input_d11.txt") as f:
    for line in f:
        if not line.strip():
            continue
        src, rest = line.strip().split(":")
        graph[src] = rest.strip().split()

@lru_cache(None)
def count_paths(node, seen_dac, seen_fft):
    if node == "out":
        return 1 if (seen_dac and seen_fft) else 0

    total = 0
    for nxt in graph.get(node, []):
        total += count_paths(
            nxt,
            seen_dac or (nxt == "dac"),
            seen_fft or (nxt == "fft")
        )
    return total

print(count_paths("svr", False, False))