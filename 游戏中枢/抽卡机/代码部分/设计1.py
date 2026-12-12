from path import Path
from setting import dump,load,randtool
from random import randrange 
card_up_luck={'R':1,'SR':2,'SSR':3,'UR':4}
content_path=Path(__file__).parent /'存储部分'/'储存.json'
content=load(content_path)
list=[]
def content_code():
    global content
    kk=content[0]['玩家金币']-10
    rand=randtool()
    r=randrange(1,3)
    if rand == 'R':
        kk+=5
        aa=content[1]['R']+1
        bb=content[1]['SR']
        cc=content[1]['SSR']
        dd=content[1]['UR']
        if r==1:
            print('你抽出了“米沙”！')
        else:
            print('你抽出了“御灵”')
        print('老吴摇了摇头')
        

    elif rand == 'SR':
        kk+=22
        aa=content[1]['R']
        bb=content[1]['SR']+1
        cc=content[1]['SSR']
        dd=content[1]['UR']
        if r==1:
            print('你抽出了“神之子”！')
        else:
            print('你抽出了“松卷”')
        print('老吴点了点头')

        
    elif rand == 'SSR':
        kk+=45
        cc=content[1]['SSR']+1
        aa=content[1]['R']
        bb=content[1]['SR']
        dd=content[1]['UR']
        if r==1:
            print('你抽出了“老元”！')
            print('老吴狂笑：“你也有今天！”')
        else:
            print('你抽出了“小贝”')
            print('老吴笑了')
       
        
    elif rand == 'UR':
        kk+=230
        aa=content[1]['R']
        bb=content[1]['SR']
        cc=content[1]['SSR']
        dd=content[1]['UR']+1
        if r==1:
            print('你抽出了“言皆馨儿”！')
        else:
            print('你抽出了“包老头”')
        print('老吴称赞：“可以的！”')
    list.append(kk)
    print(f'你还剩{kk}元\n')
    content=[{'玩家血量':100,'玩家金币':kk},{'R':aa,'SR':bb,'SSR':cc,'UR':dd}]
    dump(content_path,content)
while True:
    if content[0]['玩家金币'] >= 10:
        input_room=input('老吴正悠闲，"怎么样？"\n"一次十块！"')
        if input_room == 'q':
            print(f'你最多达到了{max(list)}',len(list))
            break
        else:
            content_code()
    else:
        print('菲子普：“梭哈完毕，赌去了！”')
        print(f'你最多达到了{max(list)}',len(list))
        break




