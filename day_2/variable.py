# Day 2: 30 Days of python programming
first_name = "Shreevathsa"
last_name = "Kalyan"
full_name = "Shreevathsa Kalyan"
country = "India"
city = "Bengaluru"
age = 26
year = 2026
is_married = False
is_true = True
is_light_on = False
var1, var2 = 12, 26

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(var1))
print(type(var2))

print(len(first_name))
print(len(first_name),len(last_name),len(first_name) == len(last_name))
num_one, num_two = 5,4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

import math
radius = 30
area_of_circle = math.pi * radius**2
circum_of_circle = 2*math.pi*radius
radius_input = int(input("Enter radius of circle: "))
print(f"area of circle: {math.pi * radius_input**2}")

first_name = input("Enter you first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = input("Enter your age: ")
print(first_name,last_name,country,age)
