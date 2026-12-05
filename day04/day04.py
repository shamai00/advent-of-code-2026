with open("input.txt") as t:
    barcodes=t.read()
    barcodes=barcodes.splitlines()      # to be able to address every barcode with an index

print("0123456789")
print(barcodes[0])

total=0

for barcode_read in barcodes:       # cycles through barcodes list
    sequence_length=1               # assuming a number of instructions
    while True:
        instructions=[None]*sequence_length
        conflict=False
        for position, char in enumerate(barcode_read):  # cycles through barcode
            if char=="?":                           # skip "?"
                continue
            slot=position%sequence_length           # calculating instruction position in the instructions list
            if instructions[slot] is None:          # writing current instruction to the instructions list
                instructions[slot]=char
                continue
            elif instructions[slot] != char:        # sequence_length fails
                conflict=True
                break       # breaking from for loop

        if conflict:
            sequence_length+=1
        else:
            break           # breaking from while loop

    total+=sequence_length  # sum of every barcode instruction
print("total number of instructions: ", total)


# part two:

giant_barcode=""                    # Python also has "".join(barcodes)
for barcode_read in barcodes:
    giant_barcode+=barcode_read



sequence_length=1               # assuming a number of instructions
while True:
    instructions=[None]*sequence_length
    conflict=False
    for position, char in enumerate(giant_barcode):  # cycles through giant barcode
        if char=="?":                           # skip "?"
            continue
        slot=position%sequence_length           # calculating instruction position in the instructions list
        if instructions[slot] is None:          # writing current instruction to the instructions list
            instructions[slot]=char
            continue
        elif instructions[slot] != char:        # sequence_length fails due to conflicting instructions
            conflict=True
            break                               # breaking from for loop

    if conflict:
        sequence_length+=1
    else:
        break           # breaking from while loop

print("number of instructions for giant barcode: ", sequence_length)

































#
#
#
#     char_index=0
#
#     sequence=[]
#     letter_found=False
#
#     while True:
#         if barcode_read[char_index]=="?" and not letter_found:
#             places_before_char+=1
#             char_index+=1
#             continue
#         letter_found=True
#         sequence.append(barcode_read[char_index])
#
#         print(sequence)
#         break





#    for character_index, character in enumerate(barcode_read):   # cycles through characters in selected barcode and takes their indexes
#        if character=="?":
#            print(character_index, character)



