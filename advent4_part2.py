with open('input4.txt') as fin:
    import copy
    tot = 0
    newline = []
    for line in fin:
        tline = list(line.rstrip("\n"))
        newline += tline

    for k in range(1,len(newline)+1):
        cline = copy.copy(newline)
        flag= True
        for i in range(len(newline)-k):
                if newline[i+k] == "?":
                    cline[i+k] = cline[i]
                if cline[i] != cline[i+k] and cline[i]!= "?":
                    flag = False
                    break
        if flag == True:
            break
    tot +=k

print(tot)
