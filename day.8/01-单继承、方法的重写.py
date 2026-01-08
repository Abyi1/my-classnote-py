#1.继承
#就是让类和类之间转变为父子关系，子类默认继承父类的属性和方法
#1.1 语法
#class 类名（父类名）：
#   代码块

# #1.2单继承
# class Person:
#     def eat(self):
#         print("会吃饭")
#     def sing(self):
#         print("会唱歌")
# class Girl(Person):
#     pass    #占位符，代码里面类下面不写任何东西，会自动跳过，不会报错
# class Boy(Person):
#     pass
# girl=Girl()
# girl.eat()
# girl.sing()
# boy=Boy()
# boy.eat()
# boy.sing()
# #总结：子类可以继承父类的属性和方法，就算子类自己没有，也可以使用父类的


# #1.3继承的传递（多重继承）
# #A/B/C  C（子类）继承于B（父类），B类（子类）继承A类（父类），V类具有A/B类的属性和方法
# #子类拥有父类的父类的属性和方法
# class Father:
#     def est(self):
#         print("吃饭")
#     def sleep(self):
#         print("睡觉")
# class Son(Father):
#     pass
# class Grandson(Son):
#     pass
# son=Son()
# son.sleep()
# son.est()
# grandson=Grandson()
# grandson.sleep()
# #继承的传递性就是子类拥有父类以及父类的父类中的属性和方法


#1.4重写指在子类中定义与父类相同名称的方法
#1.4.1覆盖父类方法
# class Person:
#     def money(self):
#         print("一百万需要被继承")
# class Man(Person):
#     def money(self):
#         print("自己赚一千万")
# man=Man()
# man.money()

# #1.4.2对父类方法进行扩展：继承父类的方法，子类也可以增加自己的功能
# #1.父类名.方法名（self）
# #2.super().方法名()  --更推荐
# #3.super(子类名，self)
# #super在python里面是一个特殊的类，super()是使用super类创建出来的对象，可以调用父类中的方法
# class Person:
#     def money(self):
#         print("一百万需要被继承")
#     def sleep(self):
#         print("睡觉了")
# class Man(Person):
#     def money(self):
#         #Person.money(self)
#         # super().money()
#         # super().sleep()
#         super(Man, self).money()
#         print("自己赚一千万")
# man=Man()
# man.money()


# #2.新式类写法
# # class A:     #经典类：不由任意内置类类型派生出的类
# #     pass
# class Animal:
#     def walk(self):
#         print("我会走路")
# class Dog(Animal):
#     name='富贵'
#     def bite(self):     #Dog类是派生类
#         print("我会咬人")
#     #pass       #不是派生类
# #2.2 class A()
# #2.3 class A(object)    新式类：继承了object类或者该类的子类都是新式类 ----更推荐
# #object--对象，python为所有对象提供的基类（顶级父类），提供了一些内置的属性和方法，可以使用dir（）查看
# #print(dir(object))
# #python3中如果一个类没有继承任何类，则默认继承object类，因此python3都是新式类


# #3.多继承
# #子类可以拥有多个父类，并且具有所有父类的属性和方法
# class Father(object):
#     def money(self):
#         print('拥有一百万财产需要被继承')
# class Mother(object):
#     def money(self):
#         print('拥有一百二十万财产需要被继承')
#     def appearance(self):
#         print("绝世容颜需要被继承")
# class Child(Father, Mother):
#     pass
# child = Child()
# child.money()
# child.appearance()


#3.2不同的父类存在同名的方法
#开发时，需要尽量避免这种情况
#有多个父类的属性和方法，如果多个父类具有同名方法的时候，调用就近原则
#括号内哪一个离得最近，优先调用哪一个类的方法

# #3.3 方法的搜索顺序
# #python中内置的属性__mro__可以查看方法搜索顺序
# print(Child.__mro__)
# #搜索方法时，会先按照__mro__的输出结果，从左往右的顺序查找
# #如果在当前类中找到了方法，就直接执行，不再搜索
# #如果找到最后一个类，还没有找到这个方法，程序就会报错


#3.4多继承的弊端
#容易引发冲突
#会导致代码设计的复杂度增加

