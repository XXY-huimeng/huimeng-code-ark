import random
list=['apple','banana','orange']
rand=random.choice(list)
rands=[]
rands[:]=rand
i=0
class Out(Exception):
    pass
try:
    while True:
        n=0
        i+=1
        nerou=input('put message!\n:')
        for randone in rands:
            n+=1
            if nerou == randone:
                print(f'猜对了！用了{i}次,在第{n}个位置')
                raise Out
            elif i > 10:
                print('完全没猜对呢')
                raise Out
        print(f'不对，再来！你还剩{10-i}次机会')
except Out:
    pass
