with open("input.txt") as f:
    text=f.read()

lines=text.splitlines()
numbers=[]
for i in lines:
    numbers.append(int(i))

n=1
i=0
numbers_len=len(numbers)
numbers_count=[]
unique_numbers=[]
unique_numbers_commonness=[]
first_three_max_commonness=[]
top_three_numbers=[]
pairs=[]
cycle=0
for num in numbers:
    i+=1
    for num_cnt in numbers[i:numbers_len]:
        if num_cnt == num:
            n+=1
    numbers_count.append(n)
    if num not in unique_numbers:
        cycle+=1
        unique_numbers.append(num)
        unique_numbers_commonness.append(n)
        pairs.append((n, num))
    n=1

top_three_numbers=sorted(pairs, reverse=True)[:3]
print("top three numbers:")
print("(number of repeats, number who repeats)")
print(top_three_numbers)
product1=1
product1=top_three_numbers[0][1]*top_three_numbers[1][1]*top_three_numbers[2][1]
print(product1)

'least often items:'

bottom_three_numbers=sorted(pairs)[:3]
product2=1
product2=bottom_three_numbers[0][1]*bottom_three_numbers[1][1]*bottom_three_numbers[2][1]
print("bottom three numbers:")
print(bottom_three_numbers)
print(product2)
