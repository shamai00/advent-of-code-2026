with open ("input.txt") as input_file:
    text = input_file.read()
    text = text.strip()



waypoints=[("r", 1), ("o", 2), ("y", 3), ("g", 4), ("b", 5), ("v", 6)] # all possible points
counter=0
distance=0
overflow=0
current_point=0
next_point=0
first_run=True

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

    current_point=point_value(point_name)
    if counter==len(text)-1:                    # when there is no next points, also does not work if list has only one item
        continue
    next_point=point_value(text[counter+1])
    if first_run:                               # adding a distance from initial position to the first point in the list
        first_run=False
        distance+=current_point-1
        if current_point==waypoints[0][1]:      # if the first position is r line above adds 0 so this is needed
            distance+=6                         # from initial r, robot crosses all the waypoint to the next r
    if next_point<=current_point:
        overflow=6
    distance+=(overflow+next_point)-current_point
    overflow=0
    counter+=1

print("distance: ", distance)












