with open('input4.txt') as fin:
    import copy
    tot = 0
    for line in fin:
        tline = list(line.rstrip("\n"))
        for k in range(1,len(tline)+1):
            cline = copy.copy(tline)
            flag= True
            for i in range(len(tline)-k):
                    if tline[i+k] == "?":
                        cline[i+k] = cline[i]
                    if cline[i] != cline[i+k] and cline[i]!= "?":
                        flag = False
                        break
            if flag == True:
                break
        tot +=k

    print(tot)
