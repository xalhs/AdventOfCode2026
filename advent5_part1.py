def button_press(num , button):
    if button == "":
        return num
    if button == "bksp":
        if len(num) == 1:
            return "0"
        else:
            return num[:-1]
    elif button == "oct":
        return  oct(int(num))[2:]
    elif "/" in button:
        return str(floor(int(num)/int(button[1])))
    elif "*" in button:
        return str((int(num)*int(button[1])))
    elif "->" in button:
        num = num.replace(button[0] , button[-1])
        return num
    else:
        if num == "0":
            return button
        else:
            num += button
            return num

import copy
from math import floor
with open('input5.txt') as fin:
    buttons_list = [""]
    for line in fin:
        line = (line.replace("[" , "")).rstrip("]\n")
        list1 = line.split("] ")
    buttons_list+= list1
    start = "0"
    all_num = []
    for button1 in buttons_list:
        after_1_press = button_press(start , button1)
        for button2 in  buttons_list:
            after_2_press = button_press(after_1_press , button2)
            for button3 in  buttons_list:
                after_3_press = button_press(after_2_press , button3)
                if int(after_3_press) not in all_num:
                #    $print("s "+ button1+" "+button2+" "+button3)
                #    print(after_3_press)
                    all_num.append(int(after_3_press))

    print(sum(all_num))
