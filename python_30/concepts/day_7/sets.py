# sets
# To create an empty set, we use the set() function. Empty curly brackets {} will create a dictionary.
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)

it_companies.update(['Twitter','Amex'])
print(it_companies)

it_companies.remove('Twitter')
print(it_companies)

# it_companies.remove('Twitter') # will throw error
it_companies.discard('Twitter')
print(it_companies)
# If the item is not found remove() method will raise errors, 
# so it is good to check if the item exist in the given set. However, discard() method 
# doesn't raise any errors

print(A.union(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.union(B))
print(B.union(A))
print(A.symmetric_difference(B))
# symmetric difference between two sets. It means that it returns a set that 
# contains all items from both sets, except items that are present in both sets, 
# mathematically: (A\B) ∪ (B\A)
del A,B

ages_set = set(age)
print(ages_set)
print(len(age))
print(len(ages_set))

a = 'I am a teacher and I love to inspire and teach people.'
b = a.split(" ")
print(b)
print(set(b))
print(len(set(b)))




# We can convert list to set and set to list. Converting list to set removes duplicates and 
# only unique items will be reserved
# syntax
# lst = ['item1', 'item2', 'item3', 'item4', 'item1']
# st = set(lst)  # {'item2', 'item4', 'item1', 'item3'} - the order is random, because sets in general are unordered
# print(st)

# tpl = tuple(lst)
# print(tpl[0])

# syntax
# st1 = {'item1', 'item2', 'item3', 'item4'}
# st2 = {'item2', 'item3'}
# print(st2.difference(st1)) # set() : st2 - st1
# print(st2.symmetric_difference(st1))
