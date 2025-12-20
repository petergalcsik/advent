file = open("Year2025/Resources/GiftShop.txt", "r")
lines = file.readline().split(",")
sum = 0
for line in lines:
    parts = line.split("-")
    for x in range(int(parts[0]), int(parts[1])):
        id = str(x)
        if(len(id)%2!=0):
            continue
        middle = len(id)//2
        if id[:middle]==id[middle:]:
            sum += x
print(sum)