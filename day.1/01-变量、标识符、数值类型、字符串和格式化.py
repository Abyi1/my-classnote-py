num1=3
num2=10
total=num1+num2
print(total)

a=666
print(a)
a=999
print(a)#同一变量可以反复赋值，且代码是从上往下运行的

价格=2
print(价格)#可以用中文命名，但不推荐，不符合代码的规范性


#数值类型
#1. int整型
num=8#任意大小数

#检测数据类型的方法  type（）
print(type(num))

#2.float浮点型：小数
num=0.2
print(type(num))

#3. bool布尔型    通常用于判断
#固定写法： 一个为True（真），一个为false（假）
#注意！ True和False必须严格区分大小写

#print（type（true））  #会报错
#布尔值可以当作整数对待，True相当于整数1，False相当于整数0
#print(True+False) #1+0=1
#print(True+!

#4.complex复数型（了解）
#固定写法：
#z=a+bj  ---a是实部，b是虚部，j是虚数单位
#print(type(2+3j)
ma=1+2j
ma2=2+3j  #j是固定的虚数单位，不可随意改变
print(ma+ma2)
print(ma-ma2)
print(ma*ma2)

#5.字符串str
#特点：需要加上引号，单引号和双引号都可以，包含了多行内容的时候也可以使用三引号
#name=sixstar #报错，没有引号识别成变量名，没有被赋值

#6.格式化输出
#6.1  占位符
#生成一定格式的字符串
#6.2  %
# %s 字符串（常用）
#name=‘bingbing’
#print("我的名字：%s"% name)
#注意：占位符只是占据位置，并不会被输出
# %d整数（常用）
#age = 18
#name =‘bingbing’
#print("我的名字：%s ,年龄：%d"% (name,age))

#6.3 %4d 整数
#数字设置位数，不足前面补空白
a=123
print("%010d"% a)#表示输出的整数显示位数，不足的话用0补全，超过当前位数则原样输出

#6.4 %f浮点数（常用）
#a=1.2345673
#print（‘%f’%a）
#默认后六位小数，遵循四舍五入原则

#6.5 %.4f  浮点数
#数字设置小数位数，遵循四舍五入原则
b=2.34567
print("%.7f"% b) #默认显示七位小数

#7.%%
#print("我是%%的1%%"% （））

#  f格式化
#格式：f"{表达式}"
name = 'bingbing'
age=18
print(f"我的名字是{name},我今年{age}岁了")


