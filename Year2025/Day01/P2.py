file = open("Year2025\Resources\SecretEntrance.txt", "r")
lines = file.readlines()
PointsTo = 50
Zeros = 0
for line in lines:
    for x in range(int(line[1:])):
        if line.startswith("R"):
            PointsTo += 1
        elif line.startswith("L"):
            PointsTo -= 1
        if PointsTo%100==0:
            Zeros += 1
        
print(Zeros)
file.close()