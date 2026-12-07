with open("input.txt") as in_file:
    grid=in_file.read()
    grid=grid.splitlines()

lamps={}
rejecting_lamps=set()    # set of lamps to be rejected
rejecting_neighbors=[]

# making a dictionary {lamp : set of neighbors}
for lamp in grid:
    nodes=lamp.split("-")       # extracting lamp id and putting it in first_node
    first_node=nodes[0]
    if first_node not in lamps:
        lamps[first_node]=set()     # item in dictionary keyed as first_node becomes a set if not there already
    nodes=nodes[1].split(",")      # extracting neighbor lamps and putting it into nodes
    for temp_node in nodes:     # this loop is putting all neighbors in the set which can be addressed by lamp id
        if temp_node not in lamps:
            lamps[temp_node]=set()
        lamps[first_node].add(temp_node)
        lamps[temp_node].add(first_node)    # because 1-2 has to be the same as 2-1

#print(lamps)
while True:
    # finding egde lamps, discarding them and updating dictionary
    rejecting_lamps.clear()
    for lamp, neighbors in lamps.items():
        if len(neighbors)<4:
            rejecting_lamps.add(lamp)   # making a set of lamps to be rejected
    for lamp in rejecting_lamps:    # rejecting lamps and updating dictionary
        if lamp in lamps:
            del lamps[lamp]

    # discarding other lamp's neighbors which were edge lamps
    for lamp, neighbors in lamps.items():
        for neighbor in neighbors:
            if neighbor in rejecting_lamps:
                rejecting_neighbors.append(neighbor)    # list of neighbors for rejection
        for neighbor in rejecting_neighbors:    # updating a set of one lamp's neighbors
            lamps[lamp].discard(neighbor)

    if len(lamps)==1:
        print(next(iter(lamps)))    # to print only an ID
        break





