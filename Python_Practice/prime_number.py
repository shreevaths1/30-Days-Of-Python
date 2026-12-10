num = int(input("Enter a number: "))
prime_flag = 0
if num == 1:
    print("Input number should be greater than 1")
    exit()

for i in range(1,num):
    print(i)
    if (i!=1) and (num%i == 0):
        prime_flag = 1
        break

if prime_flag == 0:
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")


print("\n\n")
# Alternate route
num = int(input("Enter a number: "))
prime_flag = 0
if num == 1:
    print("Input number should be greater than 1")
    exit()

for i in range(2,num//2 + 1):
    print(i)
    if (i!=1) and (num%i == 0):
        prime_flag = 1
        break

if prime_flag == 0:
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")