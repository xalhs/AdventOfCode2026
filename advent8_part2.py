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

    offset =   100000000000000
    pw_start = offset + pw_start
    pw = ""
    for char_pos in range(pw_start-1 ,pw_start-1+pw_len ):
        new_char_pos = char_pos
        while new_char_pos > len(seed)-1:
            len1 = len(seed)
            i = 1
            len2 = len1 +1
            while len2 < new_char_pos+1:
                i+= 1
                len1 = len2
                len2 = len2 +i

            dif = new_char_pos - len1
            new_char_pos = 2*i -2- dif
        pw += seed[new_char_pos]

    print(pw)
