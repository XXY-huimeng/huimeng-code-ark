#作业一，温度转化
temperature=float(input('输入温度：'))
print(f'{temperature}摄氏度 = {temperature*9/5+32}华氏度')

#作业二，判断闰年
year=int(input('请输入年份：'))
print(f'{year}是闰年')if year%4 == 0 and year%100 != 0 or year%400 ==0 else print(f'{year}不是闰年')

#作业三，作业等级
transcript={10:'A',9:'A',8:'B',7:'C',6:'D',5:'E',4:'E',3:'E',2:'E',1:'E',0:'E'}
score=int(input('输入一个 0～100 的分数：'))
print('成绩无效') if transcript.get(int(score/10)) == None or score > 100 else print(transcript.get(int(score/10)))

#作业四，列表统计
im,scores=0,[85, 92, 78, 60, 95, 88, 72, 100]
scores_sum,scores_sort=[im:=im+i for i in scores][len(scores)-1],sorted(scores)
print(f'总分：{scores_sum}\n平均分：{scores_sum/len(scores)}\n最高分：{scores_sort[-1]}\n最低分：{scores_sort[0]}')

#作业五，判断素数
def is_prime(n):
    return n>1 and all(n%i!=0 for i in range(2,int(n**0.5)+1))

#作业六，字符统计
word_list,input_str=[],input('输入一个字符串:')
dict_word,word_list[:]={},input_str.lower().replace(' ','')
for i in sorted(word_list):
     dict_word[i]=dict_word.get(i,0)+1
print(dict_word)