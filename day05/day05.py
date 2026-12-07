# there are some redundant things

with open("input.txt") as t:
    text=t.read()
    text=text.split()   # to be able to index the buttons


def recognize(button):
    match button:
        case _ if button.isdigit():
            return "digit", int(button), 0
        case "oct":
            return "oct", 0, 0
        case "bksp":
            return "bksp", 0, 0
        case _ if isinstance(button, str):
            match button[0]:
                    case "*":
                        operand1=button[1]
                        return "*", int(operand1), 0
                    case "/":
                        operand1=button[1]
                        return "/", int(operand1), 0
                    case _ if button[0].isdigit():  # because replece function starts with a digit
                        operand1=int(button[0])
                        operand2=int(button[-1])
                        return "rplc", operand1, operand2
                        #print("replace", button[0], "with", button[-1])


def do_the_combinations(integer, already_seen):
    temp_total=0
    number=int(integer)
    if number not in already_seen:
        already_seen.add(number)
        temp_total+=number

    for button in action_buttons.values():  # start number + one button pressed
        number=int(integer)
        action_name, operand1, operand2 = button
        number=actions[action_name](number, operand1, operand2)
        if number not in already_seen:
            already_seen.add(number)
            temp_total+=number

    for first_button in action_buttons.values():
        middle_number=int(integer)
        action_name, operand1, operand2 = first_button
        middle_number=actions[action_name](middle_number, operand1, operand2)
        for second_button in action_buttons.values():   # 3rd press, on the result of the 2nd
            action_name, operand1, operand2 = second_button
            number=actions[action_name](middle_number, operand1, operand2)
            if number not in already_seen:
                already_seen.add(number)
                temp_total+=number

    return temp_total


actions={
    "oct":  lambda number, operand1, operand2: int(oct(number)[2:]),                                                     # octal
    "bksp": lambda number, operand1, operand2: int(str(number)[:-1] or 0),                                              # backspace
    "*":    lambda number, operand1, operand2: number*operand1,                                             # multiplication
    "/":    lambda number, operand1, operand2: number//operand1,                                            # division rounded
    "rplc": lambda number, operand1, operand2: int(str(number).replace(str(operand1), str(operand2))),    # replacing digits
    "digit":lambda number, operand1, operand2: int(str(number)+str(operand1))                                  # concatenation
}   # possible actions


buttons=[]                          # list of all buttons
integers=[]                         # buttons which are integers
number_of_non_integer_buttons=0
action_buttons={}                   # all buttons dictionary
number=0
total=0                             # sum of every number reachable in at most three button presses
operand1=0  # for 1 in 1->9 and * and / and digit
operand2=0  # for 9 in 1->9
already_seen=set()      # for already_seen calculated numbers


for button_index, button in enumerate(text):    # removes brackets
    button=button.replace("[", "")
    button=button.replace("]", "")
    buttons.append(button)

print(buttons)

for button_index, button in enumerate(buttons):                 # cycles through buttons
    if button.isdigit():
        integers.append(button)                                 # stores every integer in integers list
    action_buttons[button_index]=recognize(button)              # stores every button in action_buttons dictionary
    #already_seen.add(current_button)


print(integers)
print(action_buttons)


starts = {0}
for action_name, operand1, operand2 in action_buttons.values():
    starts.add(actions[action_name](0, operand1, operand2))     # one press from 0

for start in starts:
    total+=do_the_combinations(start, already_seen)

print(total)




# for integer in integers:    # cycles through available integers
#     total+=do_the_combinations(integer, already_seen)     # this for every integer since evry combination starts with integer
# print(total)
#
# print(sorted(already_seen))




#
# def do_the_combinations(integer, already_seen):
#     temp_total=0
#     number=int(integer)
#     # already_seen.add(number)
#     #temp_total=number                                 # single press of integer button
#     if number not in already_seen:
#             already_seen.add(number)
#             temp_total+=number
#
#     for button in action_buttons.values():  # for this integer + one button pressed (combinations of two buttons)
#         number=int(integer)                 # action_buttons.values() gives returned tuples
#         action_name, operand1, operand2 = button
#         number=actions[action_name](number, operand1, operand2)
#         if number not in already_seen:
#             already_seen.add(number)
#             temp_total+=number
#         print(operand1, operand2, number, action_name, temp_total)
#
#     for first_button in action_buttons.values():
#         middle_number=int(integer)
#         action_name, operand1, operand2 = first_button
#         middle_number=actions[action_name](middle_number, operand1, operand2)
#         starts = {0}
#         for action_name, operand1, operand2 in action_buttons.values():
#             starts.add(actions[action_name](0, operand1, operand2))
#         for start in starts:
#             total+=do_the_combinations(start, already_seen)
#             if number not in already_seen:
#                 already_seen.add(number)
#                 temp_total+=number
#
#     return temp_total
#













