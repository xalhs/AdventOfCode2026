with open('input1.txt') as fin:
    dict1 = {}
    for line in fin:
        num = int(line.rstrip("\n"))
        if num in dict1:
            dict1[num] +=1
        else:
            dict1[num] =1

    max_num = 0
    for item in dict1:
        if dict1[item] > max_num:
            max_num = dict1[item]
    list1 = []
    for i in range(max_num, 0, -1):
        for item in dict1:
            if  dict1[item] == i:
                list1.append(item)

    print(list1[-1]*list1[-2]*list1[-3])
