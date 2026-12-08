# 1 Check the python version you are using
# python --version

# 2 Open the python interactive shell and do the following operations. The operands are 3 and 4
print(3+4)
print(3-4)
print(3*4)
print(3%4)
print(3/4)
print(3**4)
print(3//4)

# 3 Write strings on the python interactive shell. The strings are the following:
print("Shree")
print("Kalyan")
print("India")
print("I am enjoying 30 days of python")

# 4 Check the data types of the following data:
print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4-4j))
print(type(['Asabeneh', 'Python', 'Finland']))
print(type("Shree"))
print(type("Kalyan"))
print(type("India"))

# Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.
print(f"Integer : {-4}, Data Type: {type(-4)}")
print(f"Float : {-4.9}, Data Type: {type(-4.9)}")
print(f"Complex : {-4+5j}, Data Type: {type(-4+5j)}")
print(f"String : {"Honda"}, Data Type: {type("Honda")}")
print(f"Boolean : {True}, Data Type: {type(True)}")
print(f"List : {[1,2,"Hello"]}, Data Type: {type([1,2,"Hello"])}")
print(f"Tuple : {(1,2,"Hello")}, Data Type: {type((1,2,"Hello"))}")
print(f"Set : {{1,2,'Hello'}}, Data Type: {type({1,2,'Hello'})}")
print(f"Set : {{1:'Python',2:'Java',3:'C'}}, Data Type: {type({1:'Python',2:'Java',3:'C'})}")

# Find an Euclidean distance between (2, 3) and (10, 8)
import math
d = round(math.sqrt((2-10)**2 + (3-8)**2),2)
print(d)