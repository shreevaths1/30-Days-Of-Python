# in dictionaries, 
# Dictionary keys must be unique and hashable. 
# Data types such as strings, integers, floats, and tuples containing 
# only hashable elements can be used as keys. Mutable built-in containers 
# such as lists, sets, and dictionaries cannot be used as keys because they are unhashable.
# Dictionary values, on the other hand, can be of any data type and can contain duplicates.

dog = {}
print(dog)

dog['name'] = 'Inbaraj'
dog['breed'] = 'Shihtzu'
dog['legs'] = 4
dog['age'] = 5

print(dog)

student = {}
student['first_name'] = 'Sarath'
student['last_name']= 'Venkat'
student['gender'] = 'Male'
student['age'] = 21
student['marital_status'] = 'Unmarried'
student['skills'] = ['Communication','Discipline','Analytical Thinking']
student['country'] = 'India'
student['city'] = 'Bengaluru'
student['Address'] = 'HSR Layout'

print(student)

print(len(student))
print(student['skills'])
print(type(student['skills']))

student['skills'].insert(0,'Mathematics')
print(student)

print(list(student.keys()))
print(list(student.values()))

print(list(student.items()))

# del student['last_name_']
student.pop('last_name')
print(student)

student.popitem()
print(student)

print(dog)
# print(dog.pop('name'))

# del dog; print(dog)

# Both del and pop() are used to remove a key-value pair from a Python dictionary. 
# The main difference is that pop() returns the removed value, whereas del does not.