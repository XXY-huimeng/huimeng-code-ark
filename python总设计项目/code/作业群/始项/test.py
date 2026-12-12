word_list,input_str=[],input('输入一个字符串:')
dict_word,word_list[:]={},input_str.lower().replace(' ','')
for i in sorted(word_list):
     dict_word[i]=dict_word.get(i,0)+1
print(dict_word)