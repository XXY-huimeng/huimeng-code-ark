from path import Path
import json
player={'name':'溯','hp':100,'level':5}
content=Path(r'D:\python总设计项目\Quanwen\json\lianxi1_1.json')
with open(content,'w',encoding='UTF-8') as f:
    json.dump(player,f,ensure_ascii=False)
with open(content,'r',encoding='UTF-8') as f2:
    data=json.load(f2)
print(data)