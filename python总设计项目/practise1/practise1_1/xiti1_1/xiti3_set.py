from path import Path
import json
def set_up(cont,acept,acept2,acept3):
    with open(cont,'w',encoding='utf-8') as f1:
        content={"data":  [{"card_count":acept,"grep_count":acept2,'gold_count':acept3}]}
        json.dump(content,f1,ensure_ascii=False,indent=4)



class card_set:
    
    def __init__(self,luck,count,*arg):
        try:
            self.luck=int(luck)
            self.count=int(count)
            self.arg=arg
            self.madd=0
            self.fd=0
            self.card_list=0
            self.card_count=0
            self.card_grep=0
            self.card_gold=0
            self.content=Path(r'D:\python总设计项目\practise1\practise1_1\json1_1\json1_1_3_1.json')
        except (ValueError,TypeError,IndexError,json.decoder.JSONDecodeError,UnboundLocalError) as r:
            print(f'error{r}\n')
            print('no run!')

    def start_mode(self):
        if self.content.exists() and self.content.stat().st_size > 0:
            try:
                import xiti3 as x
                with open(self.content,'r',encoding='utf-8') as f:
                    card_count_data=json.load(f)
                    card_count=x.set_chou(card_count_data,0)
                    card_grep=x.set_chou(card_count_data,1)
                    card_gold=x.set_chou(card_count_data,2)
            except (AttributeError,json.decoder.JSONDecodeError,UnboundLocalError):
                    set_up(self.content,0,0,0)
#没有就重新赋值，再付给json
        else:
            card_count=0
            card_grep=0
            card_gold=0
            set_up(self.content,card_count,card_grep,card_gold)
            
        self.card_count=card_count
        self.card_grep=card_grep
        self.card_gold=card_gold

    def phycs(self):
        """判断及增值"""
        self.start_mode()
        try:
            add2=self.card_grep
            add=self.card_gold
        except (ValueError,TypeError,ZeroDivisionError) as e:
            print(f'error{e}')
        else:
            if add2 == 10:
                self.fd=5
            if add > 50 and add < 70:
                self.madd=7
            elif add >70 and add < 80:
                self.madd=0.4*add+10
            elif add >80 and add < 90:
                self.madd=0.2*add+120
            elif add == 90:
                self.madd=1000
            else:
                self.madd=0
            


    def psyrt(self):
        """判断卡牌"""
        self.start_mode()
        self.phycs()
        try:
            while True: 
                if self.luck >= 1 and self.luck <= 6+self.madd:
                    print(f'luck you!is{self.arg[0]}\n')
                    self.card_grep+=1
                    self.card_gold=0
                    self.card_count+=1
                    return self.arg[0]
                    break
                elif self.luck >=900 and self.luck <=1000 or self.fd== 5:
                    print(f'a little luck {self.arg[1]}\n')
                    self.card_grep=0
                    self.card_gold+=1
                    self.card_count+=1
                    self.fd=0
                    return self.arg[1]
                    break
                elif self.luck >6+self.madd and self.luck < 900:
                    print(f'shit you{self.arg[2]}\n')
                    self.card_grep+=1
                    self.card_gold+=1
                    self.card_count+=1
                    return self.arg[2]
                    break
        except (ValueError,TypeError,ZeroDivisionError) as q:
            print(f'error{q}')
        finally:
            set_up(self.content,self.card_count,self.card_grep,self.card_gold)

   
    def guess(self):
        """最后检测"""
        if len(self.arg) == 3 :
            self.psyrt()
        elif len(self.arg) == 1:
            self.arg=self.arg[0]
            self.psyrt()
        else:
            print('error!')

    #清空程序
def clear():
    content=Path(r'D:\python总设计项目\practise1\practise1_1\json1_1\json1_1_3_1.json')
    card_grep=0
    card_gold=0
    card_count=0
    set_up(content,card_count,card_grep,card_gold)

                