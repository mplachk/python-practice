#bubble sort
#mark plachkov

box = [12, 9, 45, 3, 67, 43]
print(box)
for x in range(len(box)):
    #inner loop
    print(box)
    for y in range(len(box)-1):
        #swap
        if box[y] > box[y + 1]:
            temp = box[y]
            box[y] = box[y + 1]
            box[y + 1] = temp

print(box)
