def depth_search(dict1 , start , depth):
    already_done = []
    to_search = [start]
    for i in range(depth):
        new_items = []
        for item in to_search:
            for next_item in dict1[item]:
                if next_item not in already_done and next_item not in new_items:
                    new_items.append(next_item)
            already_done.append(item)
        to_search = new_items

    return new_items

def distance_search(dict1 , start , end):
    already_done = []
    to_search = [start]
    found = False
    dist = 0
    while found == False:
        new_items = []
        dist += 1
        for item in to_search:
            if found == True:
                break
            for next_item in dict1[item]:
                if next_item == end:
                    found = True
                    break
                if next_item not in already_done and next_item not in new_items:
                    new_items.append(next_item)
            already_done.append(item)
        to_search = new_items

    return dist

def list_add(list1 , list2):
    list3 = []
    for i in range(len(list1)):
        list3.append(list1[i] + list2[i])
    return list3

def list_subtract(list1 , list2):
    list3 = []
    for i in range(len(list1)):
        list3.append(list1[i] - list2[i])
    return list3

def list_dist(list1 , list2):
    return abs(list1[0]-list2[0])+abs(list1[1]-list2[1])

def get_closest_edge(dict1 , start , edges, corners, length):
    if start in edges or start in corners :
        return [0,start]
    already_done = []
    to_search = [start]
    for i in range(length):
        new_items = []
        for item in to_search:
            for next_item in dict1[item]:
                if next_item not in already_done and next_item not in new_items:
                    new_items.append(next_item)
                    if next_item in edges:
                        return[i+1,next_item]
            already_done.append(item)
        to_search = new_items

def get_ordinary_coords(dict1 , corners, edges, length , point):
    global ordinary_coords
    if point in ordinary_coords:
        return ordinary_coords[point]

    [min_dist , min_edge] =  get_closest_edge(dict1 , point , edges, corners, length)
    if ordinary_coords[min_edge][1] == 0 or ordinary_coords[min_edge][1] == length-1:
        return [ordinary_coords[min_edge][0] , abs(ordinary_coords[min_edge][1] - min_dist)]
    else:
        return [abs(ordinary_coords[min_edge][0] - min_dist) , ordinary_coords[min_edge][1]]

def D_4_transform(point, rotation, length , invert_x = False):
    if rotation == 0:
        new_point = point
    elif rotation == 1:
        new_point = [point[1] , length -1-point[0]]
    elif rotation == 2:
        new_point = [length -1-point[0] , length -1-point[1]]
    elif rotation == 3:
        new_point = [length -1-point[1] , point[0]]

    if invert_x == True:
        new_point = [length - 1 - new_point[0] , new_point[1]]
    return new_point
from math import *
with open('input6.txt') as fin:
    dict1 = {}
    for line in fin:
        parts = (line.rstrip("\n")).split("-")
        start_id = parts[0]
        for other_id in parts[1].split(","):
            if start_id in dict1:
                if other_id not in dict1[start_id]:
                    dict1[start_id].append(other_id)
            else:
                dict1[start_id] = [other_id]

            if other_id in dict1:
                if start_id not in dict1[other_id]:
                    dict1[other_id].append(start_id)
            else:
                dict1[other_id] = [start_id]

    corners = []
    for item in dict1:
        if len(dict1[item]) == 2:
            corners.append(item)
    edges = []
    for item in dict1:
        if len(dict1[item]) == 3:
            edges.append(item)
    coords = {"1": [47,30] , "2": [29,59] , "3": [56,35]}
    global ordinary_coords
    ordinary_coords = {}
    length = int(sqrt(len(dict1)))
    set1 = set(depth_search(dict1 , corners[0] , length-1))
    ordinary_coords[corners[0]] = [0,0]
    for i, side in enumerate(dict1[corners[0]]):
        already_done = [corners[0]]
        point = [0,0]
        point[i] = 1
        new_point = side
        ordinary_coords[new_point] = point
        for j in range(2,length):
            point = [0,0]
            point[i] = j
            for dir in dict1[new_point]:
                if dir not in already_done and (dir in edges or dir in corners):
                    break
            already_done.append(new_point)
            new_point = dir
            ordinary_coords[new_point] = point

        new_corner = new_point
        for j in range(1,length):
            point = [0,0]
            point[i] = length - 1
            point[1-i] = j
            for dir in dict1[new_point]:
                if dir not in already_done and (dir in edges or dir in corners):
                    break
            already_done.append(new_point)
            new_point = dir
            ordinary_coords[new_point] = point

    for point in coords:
        ordinary_coords[point] = get_ordinary_coords(dict1 , corners, edges, length , point)
    flag = False
    for r in range(4):
        for invert_x in [False, True]:
            new_coords= {}
            offset = list_subtract(coords["1"] , D_4_transform(ordinary_coords['1'] , r , length , invert_x))
            new_coords["2"] = list_add(offset , D_4_transform(ordinary_coords['2'] , r , length , invert_x) )
            new_coords["3"] = list_add(offset , D_4_transform(ordinary_coords['3'] , r , length , invert_x) )
            if new_coords["2"] == coords["2"] and new_coords["3"] == coords["3"]:
                flag = True
                ordinary_coords["2026"] = get_ordinary_coords(dict1 , corners, edges, length , "2026")
                new_coords["2026"] = list_add(offset , D_4_transform(ordinary_coords['2026'] , r , length , invert_x) )
                break

        if flag == True:
            break
    print(new_coords["2026"])
