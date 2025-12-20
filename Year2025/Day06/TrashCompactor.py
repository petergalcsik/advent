def main():
    with open("Year2025/inputs/TrashCompactor.txt") as f:
        lines = [line.split() for line in f]

    # First 4 rows = numbers (convert to int)
    numbers = [list(map(int, row)) for row in lines[:4]]

    # Last row = operators (strings)
    ops = lines[4]

    cols = len(numbers[0])
    total = 0

    for col in range(cols):
        op = ops[col]

        # start based on operator
        result = 1 if op == '*' else 0

        for row in range(4):
            value = numbers[row][col]
            if op == '+':
                result += value
            elif op == '*':
                result *= value

        total += result

    print(total)

main()
