def canRollBeAccessed(linesArray, x, y):
    count = 0
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            nx, ny = x+dx, y+dy
            if 0 <= nx < len(linesArray) and 0 <= ny < len(linesArray[0]):
                if not (dx == 0 and dy == 0) and linesArray[nx][ny] == "@":
                    count += 1
    return count < 4

def main():
    with open("Year2025/inputs/PrintingDept.txt","r") as f:
        grid = [list(line.strip()) for line in f]

    total_removed = 0
    while True:
        to_remove = []
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == "@" and canRollBeAccessed(grid,x,y):
                    to_remove.append((x,y))

        if not to_remove:
            break  

        for x, y in to_remove:
            grid[x][y] = "A" 
        total_removed += len(to_remove)

    print(total_removed)
main()