a = 'Thirty' + ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python'
print(a)

print('Coding' + ' ' + 'For' + ' ' + 'All')

company = "Coding For All"
print(company)

print(len(company))

print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[0:6])

print(company.find('Coding'))
print(company.rfind('Coding'))
print(company.index('Coding'))
print(company.rindex('Coding'))

print(company.replace('Coding','Python'))
print("Python For Everyone".replace("Everyone","All"))

print("Coding For All".split(' '))

print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(","))

print('Coding For All'[0])

print(len('Coding For All')-1)

print('Coding For All'.index('C'))
print('Coding For All'.index('F'))
print('Coding For All People'.rfind('l'))

# Difference between index and find is just about how it handles when given substring is not found 
# index return ValueError exception whereas find returns 0
print('You cannot end a sentence with because because because is a conjunction'.find('because'))
print('You cannot end a sentence with because because because is a conjunction'.rfind('because'))

sentence = 'You cannot end a sentence with because because because is a conjunction'
print(sentence[sentence.find('because'):sentence.rfind('because')+(len('because'))])

print('Coding For All'.startswith('Coding'))
print('Coding For All'.endswith('coding'))

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

l = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(l))

print('I am enjoying this challenge.\nI just wonder what is next.')

print('Name\tAge\tCountry\tCity\nShree\t250\tFinland\tHelsinki')

radius = 10
area = 3.14 * radius ** 2
print('radius = {}'.format(radius))
print('area = 3.14 * {} ** 2'.format(radius))
print('The area of a circle with radius {} is {} meters square'.format(radius,int(area)))

a, b = 8, 6
print('{} + {} = {}'.format(a,b,a+b))
print('{} + {} = {}'.format(a,b,a-b))
print('{} + {} = {}'.format(a,b,a*b))
print('{} + {} = {:.2f}'.format(a,b,a/b))
print('{} + {} = {}'.format(a,b,a%b))
print('{} + {} = {}'.format(a,b,a//b))
print('{} + {} = {}'.format(a,b,a**b))