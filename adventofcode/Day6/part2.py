def solve_cephalopod_math(file_path):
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
        numbers = []
        rows = len(lines)
        cols = len(problem)

        # Read each number from right-to-left columns
        for col_idx in reversed(range(cols)):
            num_str = ''.join(problem[col_idx][row] for row in range(rows - 1)).strip()
            if num_str:
                numbers.append(int(num_str))

        # Operator is at the bottom row, take rightmost column's bottom
        op = ''.join(problem[col_idx][rows - 1] for col_idx in reversed(range(cols))).strip()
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
grand_total = solve_cephalopod_math(file_path)
print("Grand total:", grand_total)
