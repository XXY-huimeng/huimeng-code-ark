#five
def add(a,b):
    return a + b
print(add(3,5))

#six
dict={'apple':3,'banana':5,'orange':2}
list2=[]
for dicts in dict.values():
    list2.append(dicts)
an=max(list2)
m=0
for sons in list2[:]:
    m+=1
    if sons == an:
        break
n=0
for dict2 in dict.keys():
    n+=1
    if n==m:
        print(dict2)
        break
#对比
dict_code={'apple':3,'banana':5,'orange':2}
nmd=max(dict_code,key=dict_code.get)
print(nmd)