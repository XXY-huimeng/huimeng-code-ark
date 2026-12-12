contain=input('请输入内容：\n')
ch_alp=[]
ch_dig=[]
ch_spa=[]
for ch in contain:
    if ch.isalpha():
        ch_alp.append(ch)
    elif ch.isdigit():
        ch_dig.append(ch)
    elif ch.isspace():
        ch_spa.append(ch)
        
print(ch_alp,'is a salpha')
print(ch_dig,'is a digit')
print(f'append:{len(ch_spa)}')
