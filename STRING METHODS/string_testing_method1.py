#string testing methods
#mark plachkov

box = 'house'
numbers = '123456'
mix = 'Hoe69'
sp = '   '

#is alphabet + numeric
#isalnum()
if mix.isalnum():
    print('True')
else:
    print('False')
#is alphabet
#isalpha()
if box.isalpha():
    print('True')
else:
    print('False')
#is numeric
#isdigit()
if numbers.isdigit():
    print('True')
else:
    print('False')
#is lower case
#islower()
if mix.islower():
    print('True')
else:
    print('False')
#only spaces
#isspace()
if sp.isspace():
    print('True')
else:
    print('False')
#is upper case
#isupper()
if mix.isupper():
    print('True')
else:
    print('False')
