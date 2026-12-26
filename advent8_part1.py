with open('input8.txt') as fin:
    import copy
    tot = 0
    for line in fin:
        line = line.rstrip("\n")
        if "Seed" in line:
            seed = line.split("Seed: ")[1]
        elif "Password start:" in line:
            pw_start = int(line.split("Password start: ")[1])
        elif "Password length:" in line:
            pw_len = int(line.split("Password length: ")[1])

    i = 1
    while len(seed) < pw_len+pw_start:
        for j in reversed(list(range(i-1 , 2*i-1))):
            seed+= seed[j]
        i +=1

    pw = seed[pw_start-1:pw_start-1+pw_len]
    print(pw)
