num = int(input("Which number you want factorial of? :"))
def factorial(n):
    if n == 0:
        return 1
    return n*factorial(n-1)

print(factorial(num))