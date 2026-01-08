#1.递归函数
#1.1含义
#如果一个函数在内部不调用其他的函数，而是调用它本身的话，这个函数就是递归函数。
#1.2条件
#  1.必须有一个明确的结束条件---递归出口
#  2.每进行更深一层的递归，问题规模相比上次递归都要有所减少
#  3.相邻两次重复之间有紧密的联系
#
# #普通函数实现计算1-100和
# def add():
#     s=0
#     for i in range(1,101):
#         s=s+i
#     print(s)
# add()
from tkinter.font import names


# #递归函数
# # def add2(n):    #要累加到第n项
# #     return n+add2(n)    #报错，递归超出最大深度   5+add2(4)--5+4+add(3)--5+4+3+add2(2)
# # print(add2(100))
# def add2(n):
#     #如果是1，就返回1 ----明确的结束条件
#     if n==1:
#         return 1
#     #如果不是1，重复执行累加并返回结果
#     return n+add2(n-1)
# print(add2(100))


# #斐波那契数列：
# #1，1，2，3，5，8，13......
# #规律：从第三项开始，每一项都等于前两项之和，即n=(n-2)+(n-1)   n--当前项  n-1--前一项  n-2--前前一项
# def funa(n):
#     if n<=1:
#         return 1
#     return funa(n-2)+funa(n-1)
# print(funa(3))

#1.3优点：
#简洁、逻辑清晰、解题更具有思路
#1.4缺点：
#使用递归函数的时候，需要反复调用函数，耗内存，运行效率低




# #2.闭包
# #2.1条件
# #  1.函数嵌套（在函数里面再定义函数）
# #  2.内层函数使用外层函数的局部变量
# #  3.外层函数的返回值是内层函数的函数名
# def outer():
#     n=10    #外层函数的局部变量
#     def inner():
#        print(n)
#     #外层函数的返回值是内层函数的函数名
#     return inner
# #第一种写法：
# outer()()
# #第二种写法：
# ot=outer()     #调用外函数
# ot()           #调用内函数


# def outer(m):
#     n=10
#     def inner(o):
#         print("计算结果：",m+n+o)
#     return inner
# outer(20)(20)
# # ot=outer(20)
# # ot(20)



# #2.2 函数引用
# def funa():
#     print(123)
# print(funa)   #函数里面保存了函数所在位置的引用

#id():判断两个变量是否是同一个值的引用
#a=1  #a只不过是一个变量名，存的是1这个数值所在的地址，就是a里面存了数值1 的引用
#内存地址发生变化，以外值也发生了变量
#def test1():   #test1也只不过是一个函数名，里面存了这个函数所在位置的引用
#te=test1
#te（）   #通过引用调用函数

# #2.3 每次开启内函数都在使用同一份闭包变量
# def outer(m):
#     print("outer()函数中的值：",m)
#     def inner(n):
#         print("inner()函数中的值：",n)
#         return n+m
#     return inner
# print(outer(10)(40))


#总结：使用闭包的过程中，一旦外函数被调用一次，返回了内函数的引用，虽然每次调用内函数，会开启一个函数，执行后消亡，
#但是闭包变量实际上只有一份，每次开启内函数都在使用同一份闭包变量



# #4.装饰器
# def test02():
#     print("发送信息")
# def test(fn):
#     print("开始注册")
#     print("登录")
#     fn()     #调用要传入的函数
# test(test02)

#4.1作用：装饰器本质上就是一个闭包函数，可以在不改变原有代码情况下添加新的功能
#条件：
#   1.不修改源程序或函数的代码
#   2.不改变函数或程序的调用方法
#

# #4.2标准版装饰器
# def send():
#     print("发消息")
# #send（） 装饰器函数
# def send2():
#     print("转账520")
# #闭包的三个条件
# #1.函数嵌套
# #2.内函数要使用外函数的局部变量
# #3.外函数的返回值是内函数的函数名
# def outer(fn):    #外层函数fn是形参，但是往里面传的是被装饰的函数名：send
#     def inner():    #内层函数
#         print("登录...")
#         fn()  #其实是send()
#     return inner
# print(outer(send))
# outer(send)()

#装饰器原理就是将原有的函数名重新定义为原函数为参数的闭包


# #4.3 语法糖
# #格式：@装饰器名称
# def outer(fn):
#     def inner():
#         print("登录...")
#         #执行被装饰的函数
#         fn()
#     return inner
# @outer
# #注意！装饰器名称后面不要加上（），不加是引用，加了是调用函数，返回该函数要返回的值
# def send():
#     print ("发送消息：笑死我了")
# send()
#
# def send2():
#     print("发送消息：哈哈哈")
# send2()


# #4.4 被装饰的函数有参数
# def outer(fn):
#     def inner(name):    #内函数，name是内函数的参数
#         print(f"{name}是inner函数中的参数")
#         fn(name)
#     return inner
# #@outer
# def func(bingbing):
#     print("这是被装饰的函数")
# # func('bingbing')
# outer(func)('bingbing')


# #4.5被装饰的函数有可变参数*args，**kwargs
# #被装饰的函数
# def func(*args,**kwargs):      #*是元组形式，**是字典形式
#     print(args)
#     print(kwargs)
# func(name='bingbing')
# #装饰器函数
# def outer(fn):
#     def inner():
#         print(fn)
#     return inner
# #函数必须被调用才会执行
# print(outer('test'))


#4.6 多个装饰器
#第一个装饰器
def deco1(fn):
    def inner():
        return"哈哈哈"+fn()+"呵呵呵"
    return inner
#第二个装饰器
def deco2(fn):
    def inner():
        return"奈斯"+fn()+"非常优秀"
    return inner
#第三个装饰器
def deco3(fn):
    def inner():
        return"你好"+fn()+"嘻嘻"
    return inner
#被装饰的函数一
@deco1
@deco2
@deco3
def test1():
    return"晚上在学习python基础"
print(test1())

#多个装饰器的装饰过程，离函数最近的装饰器先装饰，然后外面的装饰器再进行装饰，由内到外的装饰过程
