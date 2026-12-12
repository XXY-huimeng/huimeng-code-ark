import json as j
import random as r
from path import Path
def dump(path,content):
    with open(path,'w',encoding='utf-8') as f:
        j.dump(content,f,indent=4,ensure_ascii=False)

def load(path):
    with open(path,'r',encoding='utf-8') as f:
        return j.load(f)

card_UP_random_number={1:'R',2:'SR',3:'SSR',4:'UR'}
content_path=Path(__file__).parent /'存储部分'/'储存.json'
count_path=Path(__file__).parent /'存储部分'/'概率累计.json'
content_zero=[{'玩家血量':100,'玩家金币':100},{'R':0,'SR':0,'SSR':0,'UR':0}]
count_zero={'R':0,'SR':0,'SSR':0,'UR':0}
count=load(count_path)

def count_card(a,b,c,d):
    global count
    if a!=0:
        aa= count['R']+a
    else:
        aa=0
    if b!=0:
        bb=count['SR']+b
    else:
        bb=0
    if c!=0:
        cc=count['SSR']+c
    else:
        cc=0
    if d!=0:
        dd=count['UR']+d
    else:
        dd=0
    count={'R':aa,'SR':bb,'SSR':cc,'UR':dd}
    dump(count_path,count)

def randtool():
    luck=r.randrange(1,1001)
    if luck in range(1,4) or count['UR'] >= 1000:
        count_card(1,1,1,0)
        return card_UP_random_number[4]
    elif luck in range(4,55) or count['SSR'] >=100:
        count_card(1,1,0,1)
        return card_UP_random_number[3]
    elif luck in range(55,146) or count['SR'] >= 10:
        count_card(1,0,1,1)
        return card_UP_random_number[2]
    else:
        count_card(0,1,1,1)
        return card_UP_random_number[1]

def clear():
    dump(content_path,content_zero)
    dump(count_path,count_zero)
clear()