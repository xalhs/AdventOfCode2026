with open('input3.txt') as fin:
    map = []
    for line in fin:
        map.append(line.rstrip("\n"))
    count = 0
    for i in range(len(map)):
        for j in range(len(map[i])):
            if map[i][j] == "#":
                for k in range(1 , min(len(map[i]) -j , len(map)-i)):
                    if map[i+k][j] == "#" and map[i+k][j+k] == "#" and map[i][j+k] == "#":
                        count +=1
    print(count)
