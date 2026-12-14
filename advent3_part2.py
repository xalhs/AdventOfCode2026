with open('input3.txt') as fin:
    def list_add(list1 , list2):
        list3 = []
        for i in range(len(list1)):
            list3.append(list1[i] + list2[i])
        return list3
    def flip(list1):
        return [list1[1] , -list1[0]]
    global map
    map = []
    for line in fin:
        map.append(line.rstrip("\n"))
    global length
    global width
    length = len(map)
    width =  len(map[0])
    def in_range(list1):
        if list1[0] < length and list1[1] < width:
            return True
        return False
    def get_item(pos):
        list1 = list(pos)
        return map[list1[0]][list1[1]]
    count = 0
    for i in range(length):
        for j in range(width):
            pos = [i,j]
            if map[i][j] == "#":
                for k in range(1 , min(width -j, length-i)):
                    for h in range(min(i+1, width - j-k)):
                        dif = [-h,k]
                        pos1 = list_add(pos , dif)
                        pos2 = list_add(pos, flip(dif))
                        pos3 = list_add(pos1, flip(dif))
                        if get_item(pos1) == "#" and  get_item(pos2) == "#" and get_item(pos3) == "#":
                            count+=1
    print(count)
