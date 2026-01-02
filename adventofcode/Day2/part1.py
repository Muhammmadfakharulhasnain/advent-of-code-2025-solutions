input_string = input("Enter the ranges separated by commas: ")
items = [item.strip() for item in input_string.split(',') if item.strip()]

total_sum = 0

for item in items:
    try:
        start, end = item.split('-')
        start = int(start)
        end = int(end)
    except ValueError:
        print(f"Skipping invalid range: {item}")
        continue

    for num in range(start, end + 1):
        num_str = str(num)
        length = len(num_str)
`
        if length % 2 != 0:
            continue

        half = length // 2
        if num_str[:half] == num_str[half:]:
            total_sum += num

print(total_sum)




