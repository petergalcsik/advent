
def NumberHasPatternRepeated(n):
    biggestPatternLength = len(str(n))//2
    for patternLength in range(1, biggestPatternLength+1):
        strN = str(n)
        pattern = strN[0:patternLength]
        repeated = True
        for i in range(patternLength, len(strN), patternLength):
            if strN[i:i+patternLength] != pattern:
                repeated = False
                break
        if repeated:
            return True
            
file = open("Year2025/Resources/GiftShop.txt", "r")
lines = file.readline().split(",")
sum = 0
for line in lines:
    parts = line.split("-")
    for x in range(int(parts[0]), int(parts[1])):
        if NumberHasPatternRepeated(x):
            sum += x
print(sum)




        
print(NumberHasPatternRepeated(123111))
print(NumberHasPatternRepeated(111111))
print(NumberHasPatternRepeated(11))