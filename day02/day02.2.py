with open ("input.txt") as input_file:
    text = input_file.read()
    text = text.strip()


waypoints=[("r", 1), ("o", 2), ("y", 3), ("g", 4), ("b", 5), ("v", 6)] # all possible points
number_of_letters=6
counter=0
distance=0
overflow=0
current_point=0
next_point=0
first_run=True
letters_count={waypoints[0][0]:0, waypoints[1][0]:0, waypoints[2][0]:0, waypoints[3][0]:0, waypoints[4][0]:0, waypoints[5][0]:0}

def letter_counter(point_name):
    letters_count[point_name]+=1

def point_value(point_name):                    # function for calculating letter values
    match point_name:
        case "r":
            return waypoints[0][1]
        case "o":
            return waypoints[1][1]
        case "y":
            return waypoints[2][1]
        case "g":
            return waypoints[3][1]
        case "b":
            return waypoints[4][1]
        case "v":
            return waypoints[5][1]

for point_name in text:
    letter_counter(point_name)
    current_point=point_value(point_name)
    if counter==len(text)-1:                    # when there is no next points, also does not work if list has only one item
        continue
    next_point=point_value(text[counter+1])
    if first_run:                               # adding a distance from initial position to the first point in the list
        first_run=False
        distance+=current_point-1
        if current_point==waypoints[0][1]:      # if the first position is r line above adds 0 so this is needed
            distance+=number_of_letters         # from initial r, robot crosses all the waypoint to the next r
    if next_point<=current_point:
        overflow=number_of_letters
    distance+=(overflow+next_point)-current_point
    overflow=0
    counter+=1

print("distance: ", distance)

# part two:

number_to_letter={1:"r", 2:"o", 3:"y", 4:"g", 5:"b", 6:"v"}

while_count=0
long_path=0
position=1
current_index=2 # starting from red, in first pass it is reduced by 1
while while_count<6:
    while_count+=1
    current_index=(current_index-1)%6           # cycles over all the letters backwards from red
    if current_index==0:
        current_index=6

    count = letters_count[number_to_letter[current_index]]  # number of letter repeatability
    if count==0:    # if there is no that letter
        continue

    first_move=(current_index-position)%6
    if first_move==0:
        first_move=6
    long_path+=first_move+(count-1)*6   # -1 because that 1 is the first_move
    position=current_index

print("the logest path: ", long_path)


