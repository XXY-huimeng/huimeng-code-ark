from path import Path
import json
class Tool1:
    def __init__(self,pathed,content=0,indents=4):
        self.pathed=pathed
        self.content=content
        self.indents=indents

    def r_j(self):
        if self.pathed.exists() and self.pathed.stat().st_size > 0:
            with open(self.pathed,'r',encoding='utf-8') as f:
                data=json.load(f)
            print(data)
        else:
            print('不吃垃圾，谢谢！')
        

    def w_j(self):
        with open(self.pathed,'w',encoding='utf-8') as f2:
            json.dump(self.content,f2,ensure_ascii=False,indent=self.indents)
        
