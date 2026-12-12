event_set={'event1':1.1,'event2':2.1,'event3':3.1}
event_list=['event1','event2','event3']
event1_set={1.1:'一号门处于关闭状态，'}
event2_set={2.1:'二号门开着，'}
event3_set={3.1:'糖王在旁边站着。',3.2:'糖王消失了。'}



input('现在你处于一间密室。')
input('主持人为恐怖的糖王：唐畅。')
input('这间密室里有很多线索可以帮助你逃离恐怖糖王。')
while True:
    print(event1_set[event_set['event1']]+event2_set[event_set['event2']]+event3_set[event_set['event3']])
    print('请给出你现在的选择！')
    event_choose=int(input('1.搜索一号门，2.搜索二号门，3.跟糖王问好。'))
    if event_choose == 1:
        if event_set['event1'] == 1.1:
            input('里面有一个破旧的桌子。')
            event_set['event3']=3.2
            chose1_1=int(input('1.回去，2.自己过去检查一下。'))
            try:
                if chose1_1 == 1:
                    continue
            except ValueError:
                continue
        

