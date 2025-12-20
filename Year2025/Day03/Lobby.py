file = open("Year2025/inputs/Lobby.txt", "r")
lines = file.readlines()
sum = 0

def get2max(line):
    max1 = 0
    max1Index = 0
    for x in range(len(line)-1):
        if int(line[x]) > int(max1):
            max1 = line[x]
            max1Index = x
    max2 = 0
    for x in range(max1Index, len(line)):
        if  int(line[x]) > int(max2) and max1Index is not x:
            max2 = line[x]
    return f"{max1}{max2}"

def get12max(line):
    listOfNums = list(str(line))
    target_len = 12
    newList = []

    start = 0
    for remaining in range(target_len, 0, -1):
        endIndex = len(listOfNums) - remaining + 1
        segment = listOfNums[start:endIndex]

        max_digit = max(segment)
        max_index = start + segment.index(max_digit)

        newList.append(max_digit)

        start = max_index + 1

    return ''.join(newList)

    

def main():
    # p1
    sum = 0
    for line in lines:
        sum +=  int(get2max(line.strip())) 

    print(sum)

    # p2

    sum2 = 0
    for line in lines:
        sum2 +=  int(get12max(line.strip()))  
    print(sum2)
main()

