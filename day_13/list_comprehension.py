# Practice this: Write a lambda function which can solve a slope or y-intercept of linear functions.

# syntax
# [expression for i in iterable if condition]

# list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flattened_list = [ number for row in list_of_lists for number in row]
# print(flattened_list)    # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Lambda Function
# Lambda function is a small anonymous function without a name. It can take any number of arguments, but can only have one expression.
# Named function
# def add_two_nums(a, b):
#     return a + b

# print(add_two_nums(2, 3))     # 5
# Lets change the above function to a lambda function

# x = lambda a,b: a + b
# print(x(2,3))

# Lambda function inside another function
# def power(x):
#     return lambda n: n**x

# print(power(2)(3))

# numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
# print([i for i in numbers if i <= 0])

# list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print([j for i in list_of_lists for j in i])

# print([(0+i,1,0+i,(0+i)**2,(0+i)**3,(0+i)**4,(0+i)**5) for i in range(0,11)])

# countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# print([[j[0].upper(),j[0][:3].upper(),j[1].upper()] for i in countries for j in i])

# countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# print([{'country':j[0].upper(),'city':j[1].upper()} for i in countries for j in i])

# names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
# print([j[0]+' '+j[1] for i in names for j in i])

# Solve slope
m = lambda x1,y1,x2,y2: (y2-y1)/(x2-x1) if x1 != x2 else None
print(m(1,2,3,5))

# Solve intercept
c = lambda x,y,m: y - m*x
print(c(1,2,1.5))

