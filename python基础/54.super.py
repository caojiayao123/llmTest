"""
super关键字就是子类用来调用父类的属性和方法的
"""
class Animal:
    def __init__(self,name):
        self.name = name

class Dog(Animal):# 继承动物类
    # 所有的动物都有名字,狗不光有名字,还可以看门
    def __init__(self,name,can_guard):
        # self.name = name
        # 我既然继承了父类,那么我是不是能少写一句,就少写一句,我使用父类当中的name,使用super关键字
        super().__init__(name) # 按住ctrl+键盘左键
        self.can_guard = can_guard

my_dog = Dog("旺财",True)
print(my_dog.name)
print(my_dog.can_guard)