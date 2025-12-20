


def main():
    file = open("Year2025//inputs//Cafeteria.txt").readlines()
    ranges = []
    #p1
    idStartIndex = 0

    for x in range(len(file)):
        if file[x] =="\n":
            idStartIndex = x
            break
        else: 
            ranges.append(file[x].strip().split('-'))
    
    ids = []
    for x in range(idStartIndex+1, len(file)):
        ids.append(file[x].strip())
    
    fresh = 0
    for x in ids:
        for y in ranges:
            idRange =y
            if int(x) in range(int(idRange[0]),int(idRange[1])+1):
                fresh += 1
                break # :(((
        
    print(fresh)
    


    #p2
    ranges.sort()

    merged = []
    for start, end in ranges:
        if not merged:
            merged.append((start, end))
        else:
            last_start, last_end = merged[-1]
            if int(start) <= int(last_end) + 1:
                # Merge overlapping or contiguous ranges
                merged[-1] = (last_start, max(last_end, end))
            else:
                merged.append((start, end))
    
    # Count all numbers in merged ranges
    normalized = [(min(s, e), max(s, e)) for s, e in merged]
    total_count = sum(int(e) - int(s) + 1 for s, e in normalized)
    print(total_count)
        


main()