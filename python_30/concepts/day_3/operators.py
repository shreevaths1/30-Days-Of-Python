age = 26; print(age)
height = 180.0; print(height)
complex_ = 4+2j; print(complex_,"\n")

base = int(input("Enter base: "))
height = int(input("Enter height: "))
area_triangle = 0.5*base*height
print(f"Area of triangle: {area_triangle}\n") 

a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
print(f"Perimeter of triangle: {a+b+c}\n")

length = int(input('Enter length of rectangle: '))
width = int(input('Enter width of rectangle: '))
print(f"Area of rectangle is : {length*width}")
print(f"Perimeter of rectangle is: {2*(length+width)}\n")

import math
radius = int(input("Enter radus of circle: "))
print(f"Area of circle is {math.pi * radius**2}\n")


m = int(input("Enter value of m in y = mx + c:"))
c = int(input("Enter value of c in y = mx + c:"))
slope = m
x_intercept = -c/m
y_intercept = c
print(slope,x_intercept,y_intercept,"\n")

x1,y1 = 2,2
x2,y2 = 6,10
m = (y2-y1)/(x2-x1)
print(m,"\n")

l1 = len('python')
l2 = len('dragon')
print(l1 != l2,"\n")

y = 1
while y!=0: 
    x = int(input("Enter value of x: "))
    y = x**2 + 6*x + 9
    print(y)

print(('on' in 'python') and ('on' in 'dragon'))

print("jargon" in "I hope this course is not full of jargon")

l = len('python')
print(l)
print(float(l))
print(str(l))


n = int(input("Enter a number: "))
if n%2 == 0:
    print(f"{n} is an even number")
else:
    print(f"{n} is not an even number")

print(7//3 == int( 2.7))

print(type(10) == type('10'))

print(int(9.8) ==  10)

hours = int(input("Enter number of hours worked: "))
rate = int(input("Enter hourly rate: "))
print(f"Your weekly earning: {hours * rate}")

years = int(input('Enter number of years you have lived: '))
print(f"You have lived for {years * 365 * 24 * 60 * 60} seconds")

n = 1
print(n,n,n,n,n)
print(n+1,n,n+1,(n+1)**2,(n+1)**3)
print(n+2,n,n+2,(n+2)**2,(n+2)**3)
print(n+3,n,n+3,(n+3)**2,(n+3)**3)
print(n+4,n,n+4,(n+4)**2,(n+4)**3)