def solve_vertical_math(file_path):
    # Read worksheet
    with open(file_path, "r") as f:
        lines = [line.rstrip("\n") for line in f if line.strip()]

    # Make all lines same length
    max_len = max(len(line) for line in lines)
    lines = [line.ljust(max_len) for line in lines]

    # Transpose to columns
    columns = list(zip(*lines))

    problems = []
    current_problem = []

    # Split columns into problems by full-space columns
    for col in columns:
        if all(c == " " for c in col):
            if current_problem:
                problems.append(current_problem)
                current_problem = []
        else:
            current_problem.append(col)
    if current_problem:
        problems.append(current_problem)

    total = 0
    for problem in problems:
        # Extract numbers (all rows except last) and operator (last row)
        numbers = []
        for row in range(len(lines)-1):
            num_str = ''.join(problem[col][row] for col in range(len(problem))).strip()
            if num_str:
                numbers.append(int(num_str))
        op = ''.join(problem[col][len(lines)-1] for col in range(len(problem))).strip()
        if op == '+':
            result = sum(numbers)
        elif op == '*':
            result = 1
            for n in numbers:
                result *= n
        else:
            raise ValueError(f"Unknown operation: {op}")
        total += result

    return total

# Example usage
file_path = "worksheet.txt"  # your actual input file
grand_total = solve_vertical_math(file_path)
print("Grand total:", grand_total)
