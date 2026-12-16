def button_press(num , button):
    if button == "":
        res = num
    elif button == "bksp":
        if len(num) == 1:
            res = "0"
        else:
            res = num[:-1]
    elif button == "oct":
            res = oct(int(num))[2:]
    elif "/" in button:
        res = str(floor(int(num)/int(button[1])))
    elif "*" in button:
        res = str((int(num)*int(button[1])))
    elif "->" in button:
        num = num.replace(button[0] , button[-1])
        res = num
    else:
        if num == "0":
            res = button
        else:
            res = num + button
    if len(res) > 4:
        return num
    return res
import copy
from math import floor
with open('input5.txt') as fin:
    buttons_list = [""]
    for line in fin:
        line = (line.replace("[" , "")).rstrip("]\n")
        list1 = line.split("] ")
    buttons_list+= list1
    start = "0"
    all_num = [0]
    already_done =[]
    new_active_num = []
    while set(all_num) != set(already_done):
        active_num = [x for x in all_num if x not in already_done]
        for num in active_num:
            num_s = str(num)
            for button in buttons_list:
                new_num = button_press(num_s , button)
                if int(new_num) not in all_num:
                    all_num.append(int(new_num))
            already_done.append(num)

    print(sum(all_num))
