#1.面向对象和面向过程的区别
#面向过程（手洗）：需要实现一个功能的时候，着重的是过程，分析出一个个步骤，并把一个个步骤用一个个函数实现，再依次去调用一个个函数即可
#（每一个步骤都需要自己亲力亲为）
#面向对象（机洗）：需要实现一个功能的时候，桌子的是谁去帮我做这件事
#（可以偷懒，找别人帮我做）

#2.类和对象
#类就是一系列具有相同属性和行为的事物的统称，不是真实存在的事物
#对象是类的具体实现，是类创建出来的真实存在的事物，面向对象思想的核心
#在开发者，先有类，再有对象
#
#2.1类的三要素
#1.类名
#2.属性：对象的特征描述，用来说明是什么样子的
#3.方法：对象具有的功能（行为），用来说明能够做什么
#举例
#类名：人类
#属性：身高、体重、年龄
#方法：走路、说话、学习

#类名：洗衣机类
#属性：长度、宽度、高度
#方法：洗衣服

# # #2.2定义类
# # #基本格式
# # #class 类名:  #类名必须符合标识符规定，同时遵循大驼峰命名法，见名知意
# # #   代码块
# class Washer:
#     height=800  #类属性：就是类所拥有的属性
# # #查看类属性：类名.属性名
# # print(Washer.height)
# # #新增类属性：类名.属性名=值
# # Washer.width=450
# # print(Washer.width)
#
# #2.3创建对象
# #创建对象的过程也叫做实例化对象
# #
# #2.3.1实例化对象的基本格式：对象名=类名（）
# #实例化一个洗衣机对象
# wa = Washer()
# print(wa)    #显示的是对象在内存中的地址
# #第二次实例化
# wa2=Washer()
# print(wa2)   #内存地址不一样，说明是不同的对象，可以实例化多个对象

# #2.4实例方法和实例属性
# #2.4.1实例方法
# #由对象调用，至少有一个self参数，执行实例方法的时候，自动将调用该方法的对象赋值给self
# class Washer:
#     heigth=800 #类属性
#     def wash(self):    #self参数是类中的实例方法必须具备的
#         print("我会洗衣服")
#         print("方法中的self：",self)
#
# #实例化对象
# wa=Washer()
# print("wa：",wa)
# #对象调用方法
# wa.wash()
#
# wa2=Washer()
# print("wa2:",wa2)
# wa2.wash()
# #self代表对象本身，当对象调用实例方法时，python会自动将对象本身的引用作为参数，传递到示例方法的第一个参数self里面



# #示例方法和实例属性
# #实例属性：
# #格式：self.属性名
# class Person:
#     name="bingbing"
#     def introduce(self):
#         print("我是实例方法")
#         print(f"{Person.name}的年龄：{self.age}")
# pe=Person()
# pe.age=18
# pe.sex='女'
# #print(Person.sex)
# #实例属性只能由对象名访问，不能由类名访问
# pe.introduce()
# #访问类属性，类可以访问到，实例对象也可以访问到
# print(pe.sex)
# print(Person.name)
# #print(pe.name)
# pe2=Person()
# pe2.sex='男'
# print(pe2.sex)    #pe.sex=‘女’  是给ps对象新增的实例属性，其他对象依然是没有这个属性的
# #每实例化一次就需要添加一次，效率不高


#1.2实例属性和类属性的区别
#类属性属于类，是公共的，大家都能访问到（全局），实例对象，是私有的（局部），由对象名访问，不同对象可以有自己的实例属性


# #2.构造函数__init__()
# #作用：通常用来做属性初始化或者赋值操作
# #注意：在类实例化对象的时候，会被自动调用
# class Test:
#     def __int__(self):
#         print("__int__()函数")
# te=Test()
# class Person:
#     def __init__(self,name,age,higth):
#         self.name=name           #实例属性  姓名
#         self.age=age             #年龄
#         self.higth=higth         #身高
#     def play(self):
#         print(f'{self.name}在打王者')
#     def introduce(self):
#         print(f'{self.name}的年龄是{self.age},身高是{self.higth}')
# #实例化对象
# pe=Person('bingbing',18,160)
# pe.play()
# pe.introduce()
# #实例化第二个对象
# pe2=Person('susu',18,165)
# pe2.play()
# pe2.introduce()


# #3.析构函数 __del__()
# #删除对象的时候，解释器会默认调用__del__()方法
# class Person:
#     def __init__(self):
#         print("我是__init__()")
#     def __del__(self):
#         print("被销毁了")
# p=Person()
# del p
# #del p语句执行的时候，内存会立即被回收，会调用对象本身的__del__()方法
# print("这是最后第二行代码")
# print("这是最后一行代码")
#
# #正常运行时不会调用__del__()方法，会正常打印，对象执行结束之后，系统会自动调用__del__()
# #__del__()主要是表示该程序快或者函数已经全部执行结束


# #4.封装
# #面向对象的三大特性：封装、继承、多态
# #封装：指的是隐藏对象中一些不希望被外部所访问到的属性或方法
# class Person:
#     name="bingbing"   #类属性
# # pe=Person()
# # print(pe.name)
# print(Person().name)


# #4.2 隐藏属性（私有权限），只允许在类的内部使用，无法通过对象访问
# #在属性名或者方法面前加上两个下划线__
# class Person:
#     name='James'   #类属性
#     __age=28       #隐藏属性
#     def introduce(self):                                #实例方法
#         print(f"{Person.name}的年龄是{Person.__age}")    #在实例方法中访问类属性和隐藏属性
# pe=Person()
# print(pe.name)
# #print(pe.__age)
# #要访问隐藏属性，第一种方法
# #隐藏属性实际上是将名字修改为：_类名__属性名     _Person__age
# print(pe._Person__age)
# pe._Person__age=18
# print(pe._Person__age)
# #第二种方法:在类的内部访问
# pe.introduce()


# #4.3 私有属性/方法
# #1.xxx：普通属性/方法，如果是类中定义的，则类可以在任意地方使用
# #2._xxx：单下划线开头，声明私有属性/方法，如果定义在类中，外部可以使用，子类也可以继承
# #        但是在另一个py文件中通过from xxx import *导入的时候，无法导入
# #3.__xxx双下划线开头，隐藏属性，如果定义在类中，无法在外部直接访问，子类不会继承，要访问只能通过间接的方式
# # ，另一个py文件中通过from xxx import *导入的时候，也无法导入
# #这种命名一般是python中的魔术方法或属性，都是有特殊含义或者功能的，自己不要轻易定义
# class Person:
#     name='abcd'
#     __age=54        #隐藏属性
#     _sex='不男不女'  #私有属性
# pe=Person()
# print(pe.name)
# #print(pe.sex)   #报错，要使用对象名._属性名调用
# print(pe._sex)
# #使用对象，_类名__属性名访问隐藏属性
# print(pe._Person__age)


#4.4 隐藏方法
class Man:
    def __play(self):
        print('玩手机')
    def funa(self):
        print("平平无奇的实例方法")
        Man.__play(self)   #在实例方法中调用私有方法--不推荐
        self.__play()
man=Man()
# man._play()
man.funa()


#4.5私有方法
class Girl:
    def _buy(self):
        print("整天买买买")
girl=Girl()
girl._buy()
