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


def open_ends(map, i , j):
    if map[i][j] == "|":
        return [(i-1 , j), (i+1 , j)]
    elif map[i][j] == "-":
        return [(i , j-1), (i , j+1)]
    elif map[i][j] == "F":
        return [(i+1 , j), (i , j+1)]
    elif map[i][j] == "7":
        return [(i+1 , j), (i , j-1)]
    elif map[i][j] == "L":
        return [(i-1 , j), (i , j+1)]
    elif map[i][j] == "J":
        return [(i-1 , j), (i , j-1)]
import time
def islooped(map , i , j):
    global available_spots
    prev_coord = 0
    loop_checked = False
    init_coords = copy.deepcopy((i,j))
    items_in_loop = 0
    while loop_checked == False:
        coords = open_ends(map , i , j)
        if prev_coord == 0:
            new_coords = coords[0]
            prev_coord = copy.deepcopy((i,j))

        else:
            for coord in coords:
                if coord != prev_coord:
                    old_coords = copy.deepcopy(new_coords)
                    new_coords = coord
            prev_coord = copy.deepcopy(old_coords)

        items_in_loop += 1
        i = list(new_coords)[0]
        j = list(new_coords)[1]
        if new_coords == init_coords or map[i][j] == ".":
            loop_checked = True
    if items_in_loop == available_spots:
        evaluate_map(map)
    if new_coords == init_coords:
        return True
    else:
        return False

def evaluate_map(map):
    import sys
    dict_values = {"|":2 , "-":3 , "F":5 , "7":7, "L":11, "J":13}
    tot = 0
    for i, line in enumerate(map):
        for j, char in enumerate(line):
            if char != "#" and char != ".":
                tot += (1+i+1000*j)*dict_values[char]

    print(tot)
    sys.exit()


def try_remove(list1 , char):
    if char in list1:
        list1.remove(char)
    return list1

def hypothetical_scenario(map , char,  old_i , old_j , counter):
    map = copy.deepcopy(map)
    map[old_i][old_j] = char
    dir_list = ["up", "down" , "left" , "right"]
    dict_values = {"|":2 , "-":3 , "F":5 , "7":7, "L":11, "J":13}
    all_chars = list(dict_values)
    available_chars = copy.deepcopy(all_chars)
    if counter == 0:
        return islooped(map , old_i , old_j)

    coords = open_ends(map , old_i , old_j)
    for coord in coords:
        (i,j) = coord
        new_char = map[i][j]
        if new_char == ".":
            available_chars = copy.deepcopy(all_chars)
            if i == 0 or map[i-1][j] == "#" or map[i-1][j] == "L"  or map[i-1][j] == "-"  or map[i-1][j] == "J":
                available_chars = try_remove(available_chars , "L")
                available_chars = try_remove(available_chars , "J")
                available_chars = try_remove(available_chars , "|")
            elif map[i-1][j] == "7" or  map[i-1][j] == "F"  or  map[i-1][j] == "|":
                available_chars = try_remove(available_chars , "-")
                available_chars = try_remove(available_chars , "F")
                available_chars = try_remove(available_chars , "7")

            if i ==length -1 or map[i+1][j] == "#" or map[i+1][j] == "7" or map[i+1][j] == "F" or map[i+1][j] == "-":
                available_chars = try_remove(available_chars , "7")
                available_chars = try_remove(available_chars , "F")
                available_chars = try_remove(available_chars , "|")
            elif map[i+1][j] == "L" or map[i+1][j] == "J" or  map[i+1][j] == "|":
                available_chars = try_remove(available_chars , "-")
                available_chars = try_remove(available_chars , "J")
                available_chars = try_remove(available_chars , "L")

            if j ==0 or map[i][j-1] == "#" or map[i][j-1] == "7" or map[i][j-1] == "J" or map[i][j-1] == "|":
                available_chars = try_remove(available_chars , "7")
                available_chars = try_remove(available_chars , "J")
                available_chars = try_remove(available_chars , "-")
            elif map[i][j-1] == "-" or map[i][j-1] == "F" or map[i][j-1] == "L":
                available_chars = try_remove(available_chars , "|")
                available_chars = try_remove(available_chars , "L")
                available_chars = try_remove(available_chars , "F")

            if j ==width -1 or map[i][j+1] == "#" or map[i][j+1] == "L" or map[i][j+1] == "F" or map[i][j+1] == "|":
                available_chars = try_remove(available_chars , "L")
                available_chars = try_remove(available_chars , "F")
                available_chars = try_remove(available_chars , "-")
            elif map[i][j+1] == "-" or  map[i][j+1] == "7" or map[i][j+1] == "J":
                available_chars = try_remove(available_chars , "7")
                available_chars = try_remove(available_chars , "J")
                available_chars = try_remove(available_chars , "|")

            unavailable_chars = []
            for newer_char in available_chars:
                if hypothetical_scenario(map , newer_char,  i , j , counter-1):
                    unavailable_chars.append(newer_char)

            final_chars = [x for x in available_chars if x not in unavailable_chars]
            if len(final_chars) == 0:
                return True
            else:
                return False

def printmap(map):
    map2 = []
    for hi, lineee in enumerate(map):
        line2 = ""
        for hchar in lineee:
            line2 += hchar
        map2.append(line2.replace("." , "X"))
    for line2 in map2:
        print(line2)


def easycheck(map):
    dir_list = ["up", "down" , "left" , "right"]
    dict_values = {"|":2 , "-":3 , "F":5 , "7":7, "L":11, "J":13}
    length = len(map)
    width = len(map[0])
    prev_map = []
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


    #printmap(map)
    return map

def does_map_have_dot(map):
    for line in map:
        for char in line:
            if char == ".":
                return True
    return False

with open('input9.txt') as fin:
    import copy
    tot = 0
    map = []
    obstruction_count = 0
    for line in fin:
        line = line.rstrip("\n")
        obstruction_count += line.count("#")
        map.append(list(line))

    total_spots = len(map)*len(map[0])
    global available_spots
    available_spots = total_spots - obstruction_count


    dir_list = ["up", "down" , "left" , "right"]
    dict_values = {"|":2 , "-":3 , "F":5 , "7":7, "L":11, "J":13}
    length = len(map)
    width = len(map[0])
    map = easycheck(map)


    k = 2
    all_chars = list(dict_values)
    while does_map_have_dot(map):
        prev_map = []
        while map != prev_map:
            prev_map = copy.deepcopy(map)
            for i, line in enumerate(map):
                for j, char in enumerate(line):
                    if char == ".":
                        available_chars = copy.deepcopy(all_chars)
                        if i == 0 or map[i-1][j] == "#" or map[i-1][j] == "L"  or map[i-1][j] == "-"  or map[i-1][j] == "J":
                            available_chars = try_remove(available_chars , "L")
                            available_chars = try_remove(available_chars , "J")
                            available_chars = try_remove(available_chars , "|")
                        elif map[i-1][j] == "7" or  map[i-1][j] == "F"  or  map[i-1][j] == "|":
                            available_chars = try_remove(available_chars , "-")
                            available_chars = try_remove(available_chars , "F")
                            available_chars = try_remove(available_chars , "7")

                        if i ==length -1 or map[i+1][j] == "#" or map[i+1][j] == "7" or map[i+1][j] == "F" or map[i+1][j] == "-":
                            available_chars = try_remove(available_chars , "7")
                            available_chars = try_remove(available_chars , "F")
                            available_chars = try_remove(available_chars , "|")
                        elif map[i+1][j] == "L" or map[i+1][j] == "J" or  map[i+1][j] == "|":
                            available_chars = try_remove(available_chars , "-")
                            available_chars = try_remove(available_chars , "J")
                            available_chars = try_remove(available_chars , "L")

                        if j ==0 or map[i][j-1] == "#" or map[i][j-1] == "7" or map[i][j-1] == "J" or map[i][j-1] == "|":
                            available_chars = try_remove(available_chars , "7")
                            available_chars = try_remove(available_chars , "J")
                            available_chars = try_remove(available_chars , "-")
                        elif map[i][j-1] == "-" or map[i][j-1] == "F" or map[i][j-1] == "L":
                            available_chars = try_remove(available_chars , "|")
                            available_chars = try_remove(available_chars , "L")
                            available_chars = try_remove(available_chars , "F")

                        if j ==width -1 or map[i][j+1] == "#" or map[i][j+1] == "L" or map[i][j+1] == "F" or map[i][j+1] == "|":
                            available_chars = try_remove(available_chars , "L")
                            available_chars = try_remove(available_chars , "F")
                            available_chars = try_remove(available_chars , "-")
                        elif map[i][j+1] == "-" or  map[i][j+1] == "7" or map[i][j+1] == "J":
                            available_chars = try_remove(available_chars , "7")
                            available_chars = try_remove(available_chars , "J")
                            available_chars = try_remove(available_chars , "|")



                        unavailable_chars = []
                        for newer_char in available_chars:
                            if hypothetical_scenario(map , newer_char,  i , j , k-1):
                                unavailable_chars.append(newer_char)

                        final_chars = [x for x in available_chars if x not in unavailable_chars]
                        if len(final_chars) == 1:
                            map[i][j] = final_chars[0]
                            map = easycheck(map)
                            printmap(map)
                        if len(final_chars) == 0:
                            sys.exit()

        k+=1
    evaluate_map(map)
