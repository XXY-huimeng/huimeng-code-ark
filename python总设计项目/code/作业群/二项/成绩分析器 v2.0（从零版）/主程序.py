class Error(ValueError):
    '''给出错误抛出点'''
    pass

class Main:
    """定义主函数"""
    def __init__(self):
        '''初始化'''
        self.m=''
        self.score_all=[1,1,1,1,1,1,1,1,1,1]#测试防死用
        self.score=None

    def start(self):
        """运行"""
        while True:
            print('菜单展开')
            print('输入 1 录入，2 查看分析，0 退出')
            print()
            try:
                input_str=int(input(':'))
                print()
            except ValueError:
                print('形式不正确，请重新输入。')
                print()
                continue
            #这里导入两个关键函数
            if input_str == 1:
                self.dump_list()
            elif input_str == 2:
                self.panda_date()
            elif input_str ==0:
                break
            else:
                print('形式不正确，请重新输入。')

    def dump_list(self):
        """负责正确的录入成绩"""
        OK=True
        while OK:
            print('请输入数字（支持一次输入多个，用逗号或空格分隔）')
            print()
            self.score=input(':')
            print()
            self.score_all=self.score.replace(',',' ').replace('，',' ').split()
            try:
                m=-1
                for i in self.score_all.copy():
                    m+=1
                    i=int(i)
                    self.score_all[m]=i
                    if i < 0 or i > 100:
                        raise Error
                OK=False
            except ValueError:
                print('非正确格式，请重试！')
                print()

    def panda_date(self):
        """负责整理与输出结果"""
        level=['EEEEEEDCBAA'[i//10] for i in self.score_all]
        level_dict={'A':0,'B':0,'C':0,'D':0,'E':0}
        for i in level:
            level_dict[i]+=1
        good_person_rate=sum([int(i>=60) for i in self.score_all])/len(self.score_all)
        super_person_rate=sum([int(i>=90) for i in self.score_all])/len(self.score_all)
        print(f'人数：{len(self.score_all)}')
        print(f'总分：{sum(self.score_all)}')
        print(f'平均分：{sum(self.score_all)/len(self.score_all)}')
        print(f'最高分：{max(self.score_all)}')
        print(f'最低分：{min(self.score_all)}')
        print(f'及格率：{good_person_rate}')
        print(f'优秀率：{super_person_rate}')
        print(f'等级：A {level_dict["A"]} 人，B {level_dict["B"]} 人，C {level_dict["C"]} 人，D {level_dict["D"]} 人，E {level_dict["E"]} 人，')
        print()

if __name__=='__main__':
    ac=Main()
    ac.start()
#剩下的没大问题，不改了！
        
