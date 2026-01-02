count = 0
nums = []

# Read input numbers once
with open("inputs.txt", "r") as inputs:
    for line in inputs:
        line = line.strip()
        if line:
            nums.append(int(line))

# Read ranges
ranges_list = []
with open("ranges.txt", "r") as ranges:
    for r in ranges:
        r = r.strip()
        if r:
            low, high = map(int, r.split("-"))
            ranges_list.append((low, high))

# Check numbers against all ranges
for num in nums:
    for low, high in ranges_list:
        if low <= num <= high:
            print(f"{num} is inside range")
            count += 1
            break  # stop checking once it's inside any range

print("Count:", count)
print("Numbers:", nums)
