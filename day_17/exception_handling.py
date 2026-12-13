try:
    name = input("Enter your name: ")
    year_born = input("Enter year born: ")
    age = 2026 - year_born
    print("Your name is {}. You are {} years old.".format(name,age))
except TypeError:
    print("TypeError occured")
except ValueError:
    print("ValueError occured")
except NameError:
    print("NameError occured")

try:
    l = ['Shree',26,'Male','Unmarried']
    l[26] = 0
except TypeError:
    print("TypeError occured")
except ValueError:
    print("ValueError occured")
except IndexError:
    print("IndexError occured")
except KeyError:
    print("KeyError occured")    
else:
    print("I run with try block")
finally:
    print("Error solved!")

try:
    name = input('Enter your name:')
    year_born = input('Year you born:')
    age = 2019 - year_born
    print(f'You are {name}. And your age is {age}.')
except Exception as e:
    print(e)

r = [2,7]
print(r)
print(*r)

# unpacking list
def unpacking_person_info_1(a,b):
    print(f"You are {a} who is {b} years old.")
    try:
        print(a+b)
    except Exception as e:
        print(e)


l = ['Inba',30]
unpacking_person_info_1(*l)

# unpacking dictionaries
def unpacking_person_info(name,age):
    print(f"You are {name} who is {age} years old.")

d = {'name':'Shree','age':26}
unpacking_person_info(**d)

# packing lists

def fun(*l):
    for i in l:
        print(i)

fun(2,3,4,5,6,7,8,9)

# packing dictionaries

def fun_1(**d):
    print(type(d))
    for i,j in d.items():
        print(i," : ",j)

fun_1(name='Inba',age=26)

# enumerate
countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
for index, i in enumerate(countries):
    if i == 'Finland':
        print(f'The country {i} has been found at index {index}')

# suppose we want to loop through 2 lists parallely
fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']                    
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']
fruits_and_veges = []
for i in zip(fruits,vegetables):
    print('fruit',":",i[0],"\t",'vegetable',":",i[1])

names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']
*nordic_countries,es,ru = names
print(nordic_countries,es,ru)