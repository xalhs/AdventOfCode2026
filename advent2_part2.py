with open('input2.txt') as fin:
    tot = 0
    for line in fin:
        true_line = line.rstrip("\n")
        tot += true_line.count("r")*6
        for char in ["o" , "y" , "g" , "b", "v"]:
            tot+= (true_line.count(char)-1)*6
            tot+=5
    print(tot)
