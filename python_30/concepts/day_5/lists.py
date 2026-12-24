# For Lists focus on getting middle elements of a list


# List: is a collection which is ordered and changeable(modifiable). Allows duplicate members.

# Tuple: is a collection which is ordered and unchangeable or unmodifiable(immutable). 
# Allows duplicate members.

# Set: is a collection which is unordered, un-indexed and unmodifiable, 
# but we can add new items to the set. Duplicate members are not allowed.

# Dictionary: is a collection which is unordered, changeable(modifiable) and indexed. 
# No duplicate members.

s = {3,1,2}
# print(s[0]) # will throw TypeError
print(s)
l = [3,1,2]
print(l)

# What is meant by python lists are ordered collections?
# - Ordered: Elements maintain their positional sequence.
# - Sorted: Elements are arranged according to a particular rule, such as ascending or descending order.

l = list()
l = [1,2,3,4,5,6,7,9]

print(l)
print(len(l))

first = 0
middle = len(l)//2
last = len(l)-1
print(l[first],l[middle],l[last])

mixed_data_types = ["Shreevathsa",26,180,'Single','Bengaluru']
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle','Amazon']
print(it_companies); print(len(it_companies))
first = 0
middle = len(it_companies)//2
last = len(it_companies)-1
print(it_companies[first],it_companies[middle],it_companies[last])

it_companies.insert(0,'Amex')
print(it_companies)

it_companies[0] = it_companies[0].upper()
print(it_companies)

# print('#;  '.join(it_companies))

print("Novartis" in it_companies)

# sort() modifies existing list, sorted() does not modify existing list
it_companies.sort()
print(it_companies)

it_companies.reverse()
print(it_companies)

it_companies.sort(reverse=True)
print(it_companies)

print(it_companies[:3])
print(it_companies[-3:])

middle = len(it_companies)//2
if len(it_companies) % 2 == 0:
    print(it_companies[middle-1],it_companies[middle])
else:
    print(it_companies[middle])

it_companies.pop(0)
print(it_companies)

it_companies.pop()
print(it_companies)

it_companies.clear()
print(it_companies)

# del it_companies
# print(it_companies)

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
full_stack = front_end + back_end
print(full_stack)

redux_loc = full_stack.index('Redux')
full_stack.insert(redux_loc+1,'Python')
full_stack.insert(redux_loc+2,'SQL')
print(full_stack)

ages = [19, 22, 30, 24, 20, 25, 28, 32, 26, 31]
# ages = [19, 22, 30, 24, 20, 25, 28, 32, 26]
ages.sort()
print(ages[0],ages[-1])

print(ages)
middle = len(ages)//2
if len(ages)%2==0:
    print((ages[middle-1]+ages[middle])/2)
else:
    print(ages[middle])


print(ages[(len(ages)-1)//2],ages[(len(ages))//2])
print("Median: ",(ages[(len(ages)-1)//2] + ages[(len(ages))//2])/2)
print("First half: ",ages[:(len(ages)+1)//2])
print("Second half: ",ages[(len(ages)+1)//2:])

print(sum(ages)/len(ages))
print(ages[-1]-ages[0])

min = ages[0]
max = ages[-1]
avg = sum(ages)/len(ages)
print(abs(min-avg)==abs(max-avg))
print(abs(min-avg)); print(abs(max-avg))

countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
]

length = len(countries)
print(length)
countries_1 = countries[:(length-1)//2]
countries_2 = countries[(length-1)//2+1:]
print(len(countries_1))
print(len(countries_2))

a,b,c,*rest = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
print(a,b,c,rest)