from path import Path
import json
save=Path(r'D:\python总设计项目\practise1\practise1_1\json1_1\json1_1_1.json')
try:
    with open(save,'r',encoding='utf-8') as f:
        data=json.load(f)
except FileNotFoundError:
    print('no contract files!')
else:
    print(data)