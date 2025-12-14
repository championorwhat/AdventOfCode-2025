ranges = []
with open("input_d2.txt") as f:
    for part in f.read().strip().split(","):
        lo, hi = map(int, part.split("-"))
        ranges.append((lo, hi))

seen = set()
total = 0

for lo, hi in ranges:
    lo_len = len(str(lo))
    hi_len = len(str(hi))

    for length in range(lo_len, hi_len + 1):
        s_lo = max(lo, 10 ** (length - 1))
        s_hi = min(hi, 10 ** length - 1)

        for block_len in range(1, length // 2 + 1):
            if length % block_len != 0:
                continue

            reps = length // block_len
            if reps < 2:
                continue

            base_start = 10 ** (block_len - 1)
            base_end = 10 ** block_len - 1

            for base in range(base_start, base_end + 1):
                candidate = int(str(base) * reps)
                if candidate < s_lo:
                    continue
                if candidate > s_hi:
                    break
                if candidate not in seen:
                    seen.add(candidate)
                    total += candidate

print(total)