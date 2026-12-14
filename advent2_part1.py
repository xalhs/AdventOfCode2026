with open('input2.txt') as fin:
    dict1 = {"r": 0 ,"o" : 1, "y": 2 , "g" : 3, "b" : 4, "v" : 5}
    pos = "r"
    tot = 0
    for line in fin:
        for char in line.rstrip("\n"):
            dist = dict1[char] - dict1[pos]
            if dist <= 0:
                dist += 6
            tot += dist
            pos = char
    print(tot)
