#one
for i in range(11):
    print(i,end='')

#two
number=int(input('please put number:'))
if number > 0:
    print('为正')
elif number < 0:
    print('为负')
else:
    print('为0')

#three
list=[3,1,4,1,5,9,2,6]
list.sort()
print(list)

#four
message=input('input say:')
wen=0
for ments in message:
    if ments == 'a':
        wen+=1
print(wen)