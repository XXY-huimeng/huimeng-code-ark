from path import Path
import json
content=Path(r'D:\python总设计项目\Quanwen\json\lianxi2_1.json')
player={'name':'溯','hp':100,'level':5}
bag=['药水','钥匙','地图']
collect={'players':player,'bags':bag}
with open(content,'w',encoding='utf-8') as f:
    json.dump(collect,f,ensure_ascii=False,indent=4)
with open(content,'r',encoding='utf-8') as f2:
    data=json.load(f2)
    print(f'背包还有{len(data['bags'])}件物品！')