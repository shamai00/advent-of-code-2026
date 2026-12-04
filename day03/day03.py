with open("input.txt") as f:
    grid=f.read()

grid=grid.splitlines()
trees=set()

for row, line in enumerate(grid):       # loop: extracting coordinates for every tree
    for col, char in enumerate(line):
        if char=="#":
            trees.add((row, col))

width=len(grid[0])
total=0                 # total number of squares

for row, col in trees:              # cycles through every tree set member
    first_horizontal=(row, col)
    for other_col in range(col+1, width):   # cycles through whole line from the temporary tree coodrinates to the right
        next_horizontal=(row, other_col)    # takes the next tree on the line
        if next_horizontal not in trees:    # checks if there is really a tree in next_horizontal
            continue
        square_side=next_horizontal[1]-first_horizontal[1]   # calculates the horizontal distance between trees
        if ((first_horizontal[0]+square_side, first_horizontal[1]) in trees):       # asks if there is a tree at the same distance below the first tree
            if((first_horizontal[0]+square_side, next_horizontal[1]) in trees):     # asks if there is a tree at the same distance below the next horizontal tree
                total+=1


print("number of squares: ", total)

# part two:

total_pt2=0
for row, col in trees:
    first_tree=(row, col)
    for next_tree_row, next_tree_col in trees:
        next_tree=(next_tree_row, next_tree_col)    # takes first and next tree from the trees set
        distance=(next_tree[0]-first_tree[0], next_tree[1]-first_tree[1])            # 2D distance
        if distance[0]<=0 or distance[1]<=0:        # constraining the loop to consider only tilted to the right squares (<0) and rejecting if first_tree==next_tree
            continue
        if ((first_tree[0]+distance[1], first_tree[1]-distance[0]) in trees):        # changing distance(r,c) vector direction for 90 deg to find if there is a tree
            if ((next_tree[0]+distance[1], next_tree[1]-distance[0]) in trees):      # same with next_tree
                total_pt2+=1

print("number of squares pt2: ", total_pt2+total)











