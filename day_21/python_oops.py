# - self refers to the current object.
# - . accesses something belonging to that object.
# - name is the attribute we're accessing.

import math
class Statistics:
    def __init__(self,lst):
        self.lst = sorted(lst)

    def print_(self):
        return self.lst
    
    def count(self):
        return len(self.lst)
    
    def sum(self):
        return sum(self.lst)
    
    def min(self):
        return self.lst[0]
    
    def max(self):
        return self.lst[-1]
    
    def range(self):
        return (self.lst[-1] - self.lst[0])
    
    def mean(self):
        return math.ceil(sum(self.lst)/len(self.lst))
    
    def median(self):
        n = len(self.lst)
        med = round((self.lst[(n-1)//2] + self.lst[(n//2)])//2,0)
        return med
    
    def freq_dist(self):
        s = set(self.lst)
        frq = {}
        for i in s:
            frq[i] = 0

        for j in self.lst:
            frq[j] = frq[j] + 1

        # Calculating percentage
        per_frq = {}
        k = 0
        s = sum(list(frq.values()))
        for i,j in frq.items():
            k = (j/s)*100
            per_frq[i] = k

        per_frq = [(key,val) for val, key in per_frq.items()]

        return per_frq

    def var(self):
        m = self.mean()
        n = self.count()
        num = 0
        for x in self.lst:
            num += (x - m)**2
        var = num / n
        return var

    def std(self):
        a = self.var()
        return round(a**(1/2),1)

    def mode(self):
        s = set(self.lst)
        frq = {}
        for i in s:
            frq[i] = 0

        for j in self.lst:
            frq[j] = frq[j] + 1

        d = frq
        vals = list(d.values())
        vals.sort()
        max_freq = vals[-1]

        mode = 0
        for i,j in d.items():
            if j == max_freq:
                mode = i

        return {'mode':mode,'count':max_freq}

    def describe(self):
        print('Count:', self.count()) 
        print('Sum: ', self.sum())
        print('Min: ', self.min())
        print('Max: ', self.max())
        print('Range: ', self.range())
        print('Mean: ', self.mean()) 
        print('Median: ', self.median()) 
        print('Mode: ', self.mode())
        print('Standard Deviation: ', self.std()) 
        print('Variance: ', self.var())
        print('Frequency Distribution: ', self.freq_dist())
        
        


# ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]    
# data = Statistics(ages)
# data.describe()

# Some Flaws: 
# try/except for checking if input is a list of integers / floats
# what is there are more than one mode


# Inheritance
class Parent:
    def __init__(self,name:str,age:int):
        self.name = name
        self.age = age

    def interact(self):
        return f"You are {self.name} who is {self.age} years old."

# class child1(Parent):
#     name:str = 8
#     age:int = 9
#     height:int # This wont work

# d1 = child1()
# print(d1.interact())

# class child2(Parent):
#     def __init__(self,name:str,age:str,height:int): # init function / constructor returns None
#         super().__init__(name,age)
#         self.height = height

# d2 = child2("Sruthi",45,180)
# print(d2.interact())
# print(d2.height)

# class child3(Parent):
#     def __init__(self,name:str,age:str,height:int): # init function / constructor returns None
#         super().__init__(name,age)
#         self.height = height

#     def interact(self):
#         return f"You are {self.name} who is {self.age} years old and {self.height} cms tall."

# d3 = child3("Sruthi",45,180)
# print(d3.interact())
# print(d3.height)

class child4(Parent):
    height:int = 45

d4 = child4("Sruthi",110)
print(d4.interact())
print(d4.height)