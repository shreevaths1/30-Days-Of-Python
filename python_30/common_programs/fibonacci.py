end = int(input("How many fibonacci numbers you want to generate?: "))
print(f"Printing first {end} Fibonacci series: ")

l = [0,1]
for i in range(2,end):
    new_num = l[i-2] + l[i-1]
    # print(new_num)
    l.append(new_num)

print(f"Your final fibonacci list of numbers are: {l}")

print("\n\n")
# recursive version

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-2) + fibonacci(n-1)

end = int(input("How many fibonacci numbers you want to generate?: "))
print(f"Printing first {end} Fibonacci series: ")
for i in range(end):
    print(fibonacci(i))