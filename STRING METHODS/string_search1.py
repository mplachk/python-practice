#strings 1
#mark plachkov

string = 'CIS 106 CCP'

for ch in string:
    print(ch)

char = input('Enter the character to search for: ')

for x in string:
    if char == x:
        print('Char found')
    else:
        print('Char not found')

print(string[4])

#concatenation
name = 'fish'
house = 'cat'
pay = name + house
print(pay)

#slicing
print(string[2:5])
