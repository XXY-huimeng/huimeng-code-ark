#ten
import random as r
from zuoye5 import Dog
lwj=Dog(3,'dd')
number=r.randrange(1,101)
court=0
while True:
    court+=1
    guess=int(input('你猜多少？：'))
    if guess > number:
        print('大了！')
    elif guess < number:
        print('小了！')
    else:
        print(f'你猜对了，总共用了{court}次！')
        lwj.bark()
        break
