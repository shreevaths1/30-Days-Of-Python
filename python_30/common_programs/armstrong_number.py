# your route
num = input("Enter a number: ")
num_list = list(num)
l = len(num_list)
sum_check = 0
for i in num_list:
    sum_check = sum_check + int(i)**l

print(f"sum of digits: {sum_check}")
if sum_check == int(num):
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number")

print("\n\n")
# Alternate route
num_2 = input("Enter a number: ")
digits = [int(i) for i in num_2]
n = len(num_2)
total = sum([d**n for d in digits])
print(digits)
print(total)
if total == int(num_2):
    print(f"{num_2} is an armstrong number")
else:
    print(f"{num_2} is not an armstrong number")    