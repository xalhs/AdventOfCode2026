def two_dir_conversion(available_dir):
    if "up" in available_dir:
        if "down" in available_dir:
            return "|"
        if "left" in available_dir:
            return "J"
        if "right" in available_dir:
            return "L"
    elif "down" in available_dir:
        if "left" in available_dir:
            return "7"
        if "right" in available_dir:
            return "F"
    elif "right" in available_dir:
        return "-"


with open('input9.txt') as fin:
    import copy
    tot = 0
    map = []
    for line in fin:
        line = line.rstrip("\n")
        map.append(list(line))

    prev_map = []


    dir_list = ["up", "down" , "left" , "right"]
    dict_values = {"|":2 , "-":3 , "F":5 , "7":7, "L":11, "J":13}
    length = len(map)
    width = len(map[0])
    while map != prev_map:
        prev_map = copy.deepcopy(map)
        for i, line in enumerate(map):
            for j, char in enumerate(line):
                if char == ".":
                    available_dir = copy.deepcopy(dir_list)
                    mandatory_dir = []
                    if i ==0 or map[i-1][j] == "#" or  map[i-1][j] == "L" or  map[i-1][j] == "-" or map[i-1][j]== "J":
                        available_dir.remove("up")
                    elif map[i-1][j] == "7"or map[i-1][j] == "F" or map[i-1][j] == "|":
                        mandatory_dir.append("up")

                    if i ==length -1 or map[i+1][j] == "#" or map[i+1][j] == "7" or map[i+1][j] == "F" or map[i+1][j] == "-":
                        available_dir.remove("down")
                    elif map[i+1][j] == "L" or map[i+1][j] == "|" or map[i+1][j]== "J":
                        mandatory_dir.append("down")

                    if j ==0 or map[i][j-1] == "#" or map[i][j-1] == "7" or map[i][j-1] == "J" or map[i][j-1] == "|":
                        available_dir.remove("left")
                    elif map[i][j-1] == "L" or map[i][j-1] == "F" or map[i][j-1] == "-":
                        mandatory_dir.append("left")

                    if j ==width -1 or map[i][j+1] == "#" or map[i][j+1] == "L" or map[i][j+1] == "F" or map[i][j+1] == "|":
                        available_dir.remove("right")
                    elif map[i][j+1] == "7" or map[i][j+1] == "J" or map[i][j+1] == "-":
                        mandatory_dir.append("right")



                    if len(available_dir) == 2:
                        new_char = two_dir_conversion(available_dir)
                        map[i][j] = new_char
                    elif len(mandatory_dir) == 2:
                        new_char = two_dir_conversion(mandatory_dir)
                        map[i][j] = new_char

    tot = 0
    for i, line in enumerate(map):
        for j, char in enumerate(line):
            if char != "#" and char != ".":
                tot += (1+i+1000*j)*dict_values[char]
    print(tot)
