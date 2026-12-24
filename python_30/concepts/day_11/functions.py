# If a function has no return statement, it returns None.
# def sum_all_nums(*nums):
#     total = 0
#     print(type(nums))
#     print(nums)
#     try:
#         for num in nums:
#             total += num     # same as total = total + num 
#     except Exception as e:
#         print(e)
#     return total
# print(sum_all_nums([2, 3, 5])) # 10

# def sum_all_nums(*nums):
#     total = 0
#     print(nums)
#     return total
# print(sum_all_nums(2, 3, 5)) # 10

# def greet(name, location):
#     # Print a greeting message using the provided arguments
#     print("Hi there", name, "how is the weather in", location)

# d = {'name':['Shree','Karthik'],'location':['Bengaluru','Haryana']}
# greet(**d)

# def greet(**d):
#     print("Hi there", d['name'], "how is the weather in", d['location'])

# greet(name='Shree',location='Bengaluru')

# def add_two_numbers(a,b):
#     return a + b
# print(add_two_numbers(2,3))

# def add_all_nums(*args):
#     try:
#         s = sum(args)
#         return s
#     except Exception as e:
#         print(e)
#         print("Provide only integer / float inputs")


# print(add_all_nums(1,'2',3))

# def check_season(month:str):
#     month = month.lower()
#     if month in ('march','april','may'):
#         return 'Spring'
#     elif month  in ('june','july','august'):
#         return 'Summer'
#     elif month in ('september','october','november'):
#         return 'Autumn'
#     elif month in ('december','january','february'):
#         return 'Winter'
#     else:
#         return "Invalid Input"
    
# print(check_season('march'))
# print(check_season('Dec'))
# # print(check_season(2))

# def reverse_list(l):
#     rev = list()
#     for i in range(len(l)-1,-1,-1):
#         rev.append(l[i])
#     return rev

# print(reverse_list(["A", "B", "C",1]))

# def is_empty(par):
#     return len(par) == 0

# print(is_empty([]))

# def evens_and_odds(n):
#     count_even = 0
#     count_odd = 0
#     for i in range(0,n+1):
#         if i%2 == 0:
#             count_even += 1
#         else:
#             count_odd += 1
#     print(f"There are {count_even} even numbers and {count_odd} odd numbers.")

# evens_and_odds(100)

# def show_args(**kwargs):
#     print(kwargs)
#     s = "Received: "
#     for i,j in kwargs.items():
#         s += f"{i}: {j}, "
#     return s[0:-2]

# print(show_args(name="Alice", age=30, city="New York"))

# def type_(l):
#     s = set()
#     for i in l:
#         s.add(type(i))
#     if len(s) == 0:
#         return 'All items are same data type'
#     else:
#         return 'All items are not of same data type'

# print(type_([1,2.0,3]))

# def factorial(n):
#     fact = 1
#     for i in range(n,0,-1):
#         fact = fact * i
#     return fact

# print(factorial(100))

