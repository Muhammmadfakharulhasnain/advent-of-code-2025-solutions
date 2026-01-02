def is_repeated(num):
    s = str(num)
    n = len(s)
    # Try all possible pattern lengths
    for l in range(1, n // 2 + 1):
        if n % l != 0:
            continue
        pattern = s[:l]
        if pattern * (n // l) == s:
            return True
    return False

# Read input ranges
input_string = input("Enter ranges separated by commas: ")
ranges = [item.strip() for item in input_string.split(',') if item.strip()]

total_sum = 0

for r in ranges:
    try:
        start, end = map(int, r.split('-'))
    except ValueError:
        continue

    for num in range(start, end + 1):
        if is_repeated(num):
            total_sum += num

print("Sum of all invalid IDs:", total_sum)
