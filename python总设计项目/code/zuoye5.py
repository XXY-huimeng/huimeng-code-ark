#nine
class Dog:
    def __init__(self,age,name):
        self.age=age
        self.name=name

    def bark(self):
        print('汪汪！')

lwj=Dog(3,'asiya')
lwj.bark()