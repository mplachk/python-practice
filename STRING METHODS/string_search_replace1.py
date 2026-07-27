#string search and replace
#mark plachkov

words = 'This is Marks code at CCP'
print(words)

#endswith(substring)

if words.endswith('CCP'):
    print('True')
else:
    print('False')

#find(substring)

index = words.find('code')
print('At index',index)


#replace(old,new)

new = words.replace('CCP','school')
print(new)

#startswith(substring)

if words.startswith('This'):
    print('True')
else:
    print('False')

#spliting a string
    
wordslist = words.split()
print(wordslist)
