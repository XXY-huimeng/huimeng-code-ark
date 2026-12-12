from path import Path
import json
from setting import Tool1
content=Path(r'D:\python总设计项目\Quanwen\json\lianxi2_2.json')
player={'name':'溯','hp':100,'level':5}
bag=['药水','钥匙','地图']
collect={'players':player,'bags':bag}
jdu=Tool1(content,collect)
jdu.w_j()
jdu.r_j()