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

    length = int(sqrt(len(dict1)))
    set1 = set(depth_search(dict1 , corners[0] , length-1))
    for corner in corners[1:]:
        set1 = set1.intersection((depth_search(dict1 , corner , length-1)))

    print(set1)
