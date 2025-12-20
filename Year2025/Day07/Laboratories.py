def main():
    with open("Year2025/inputs/Laboratories.txt") as f:
        lines = [list(line.rstrip("\n")) for line in f]
    
    numberOfSplits = 0
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            

            # only check the line above if it exists and has that index
            if lines[i][j] == '^' and i > 0 and j < len(lines[i-1]) and lines[i-1][j] == '|':
                numberOfSplits += 1
                if j+1 < len(lines[i]):
                    lines[i][j+1] = '|'
                if j-1 >= 0:
                    lines[i][j-1] = '|'
            elif lines[i-1][j] == '|':
                lines[i][j] = '|'
    for line in lines:
        print("".join(line))
    print("Number of splits:", numberOfSplits)


    #P2
    #2 raised to the number of ^-s 
    print("Part 2 answer:", 2**numberOfSplits)

main()