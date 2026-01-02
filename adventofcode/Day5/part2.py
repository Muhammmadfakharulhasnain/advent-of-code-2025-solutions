# Read and parse ranges
ranges = []
with open("ranges.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        low, high = map(int, line.split("-"))
        if low <= high:  # skip invalid if any
            ranges.append((low, high))

# Sort by start
ranges.sort()

# Merge overlapping or adjacent ranges
merged = []
for current in ranges:
    if not merged:
        merged.append(list(current))
    else:
        last = merged[-1]
        if current[0] <= last[1] + 1:  # overlapping or adjacent
            last[1] = max(last[1], current[1])
        else:
            merged.append(list(current))

# Calculate total distinct count
total = 0
for low, high in merged:
    total += high - low + 1

print("Merged ranges:", merged)
print("Number of merged intervals:", len(merged))
print("Distinct numbers covered by ranges:", total)