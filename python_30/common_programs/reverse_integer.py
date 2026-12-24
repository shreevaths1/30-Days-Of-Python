# Your route
num = input('Enter a number: ')
reverse_num = ''
for i in range(len(num),0,-1):
    # print(i)
    reverse_num = reverse_num + num[i-1]
print(f"Reverse of number: ",reverse_num)


# Alternate route
num = input('Enter a number: ')
reverse_num_2 = num[::-1]
print(f"Reverse of number: ",reverse_num_2)

# NOTE: In Python, Slicing operation [::-1] creates a new string that is a reversed copy of the original string.