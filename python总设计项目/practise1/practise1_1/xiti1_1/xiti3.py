from path import Path
import json
import random as r
from xiti3_set import card_set,clear
from time import sleep
#定义工具
def set(acept,acept2,acept3):
    with open(card_count_datas,'w',encoding='utf-8') as f1:
        content={"data":  [{"card_count":acept,"grep_count":acept2,'gold_count':acept3}]}
        json.dump(content,f1,ensure_ascii=False,indent=4)

def set_ck():
    with open(board,'w',encoding='utf-8') as f1:
        content={"data":  [{"acept":'acept2'}]}
        json.dump(content,f1,ensure_ascii=False)

def set_chou(bin,nb):
    try:
        n=list(list(bin.values())[0][0].values())[nb]
    except(ValueError,TypeError,IndexError) as f:
        print(f'error{f}')
    else:
        return n

#卡牌里的所有内容
card=['garden card','grep card','blue card']
#拿到json里的count数据
card_count_datas=Path(r'D:\python总设计项目\practise1\practise1_1\json1_1\json1_1_3.json')
if card_count_datas.exists() and card_count_datas.stat().st_size > 0:
    try:
        with open(card_count_datas,'r',encoding='utf-8') as f:
            card_count_data=json.load(f)
            card_count=set_chou(card_count_data,0)
            card_grep=set_chou(card_count_data,1)
            card_gold=set_chou(card_count_data,2)
    except AttributeError:
        set(0,0,0)
#没有就重新赋值，再付给json
else:
    card_count=0
    card_grep=0
    card_gold=0
    set(card_count,card_grep,card_gold)

#读取仓库
board=Path(r'D:\python总设计项目\practise1\practise1_1\json1_1\json1_1_3_1 仓库.json')


#定义抽卡次数
def choice_card_one():
    global card_count
    global card_gold
    global card_grep
    card_count+=1  #抽卡次数+1
    card_luck=r.randrange(1,1001)
    use=card_set(card_luck,card_count,card)
    n=use.guess()
    if n =='garden card':
        card_gold+=1
    else:
        card_grep+=1
    set(card_count,card_grep,card_gold)#将抽卡次数载入历史
    set_ck()


def choice_card_ten():
    for i in range(10):
        choice_card_one()  #抽卡次数+10
    set(card_count,card_grep,card_gold)

def check():
    if board.exists() and board.stat().st_size:
        with open(board,'r',encoding='utf-8') as f:
            json.load(f)
    else:
        print('仓库空空的呢~')

#用户决定
def user_play():
    while True:
        try:
            put=int(input('想干什么？\n1,十连抽\t2,单抽\t3,清空记录\t4,检查仓库\t5,退出\n:'))
        except ValueError:
            print('要数字哦，再来~\n')
            continue
            
        else:
            if put == 1:
                choice_card_ten()
            elif put == 2:
                choice_card_one()
            elif put == 3:
                clear()
            elif put == 4:
                check()
            elif put == 5:
                break
            else:
                print('你在干什么呀！\n')
        sleep(0.5)

            
user_play()

