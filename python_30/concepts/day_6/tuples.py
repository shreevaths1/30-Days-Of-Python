t = tuple()
print(t)

brothers = ("Arjun", "Rahul", "Karthik", "Vijay")
sisters = ("Priya", "Ananya", "Divya", "Sneha")

siblings = brothers + sisters
print(siblings)
print(len(siblings))

family_members = list(siblings)
family_members.append('Max')
family_members.append('Sarah')
print(family_members)

*siblings,Father,Mother = family_members
print(siblings,Father,Mother)

fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
animal_products = ('Milk','Eggs')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)

food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

print(food_stuff_lt[(len(food_stuff_lt)-1)//2],food_stuff_lt[(len(food_stuff_lt))//2])
print(food_stuff_lt[:3])
print(food_stuff_lt[-3:])

del food_stuff_lt

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)