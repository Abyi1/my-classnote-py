# #1.
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         return "动物叫声"
#
# class Dog(Animal):
#     def speak(self):
#         return Animal.speak(self)
#         # return "汪汪汪！"
# dog_a=Dog("旺财")
# print(dog_a.speak())
# #a）“汪汪汪”
# #b）super(Animal,self).speak()



# #2.
# class Vehicle:
#     def move(self):
#         return "交通工具移动"
#
# class Car(Vehicle):
#     def move(self):
#         return "汽车在公路上行驶"
#
# class ElectricCar(Car):
#     def move(self):
#         result1=Vehicle.move(self)
#         result2=Car.move(self)
#         result3= "电动车静音行驶"
#         return f"{result1}\n{result2}\n{result3}"
#         pass
# electric_car=ElectricCar()
# print(electric_car.move())



# #3.
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
# class Student(Person):
#     def __init__(self, name, age, student_id):
#         # 这里应该怎么写？
#         super().__init__(name, age)
#         self.student_id = student_id
# stu=Student("xiaoming",12, 1)
# print(stu.name)
# print(stu.age)
# print(stu.student_id)
# # 问题：
# # 补全Student类的__init__方法，正确继承父类属性






# #4.
# class Shape:
#     def area(self):
#         return 0
#
#     def perimeter(self):
#         return 0
#
#
# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
#     def perimeter(self):
#         return 2*(self.width + self.height)
#
# rect=Rectangle(100, 200)
# print(f"面积:{rect.area()}")
# print(f"周长:{rect.perimeter()}")
#
#     # 问题：重写area和perimeter方法
#     # area = width * height
#     # perimeter = 2 * (width + height)


# #5.
# class A:
#     def test(self):
#         print("A.test")
#
# class B(A):
#     def test(self):
#         print("B.test")
#         super().test()
#
# class C(A):
#     def test(self):
#         print("C.test")
#         super().test()
#
# class D(B, C):
#     def test(self):
#         print("D.test")
#         super().test()
# d=D()
# d.test()
# print(D.__mro__)


# 问题：
# a) 创建D实例，调用test()的输出顺序是什么？
# b) 解释MRO（方法解析顺序）
# #
#
#
#
#
#
#6.
# class BankAccount:
#     def __init__(self, account_holder, balance=0):
#         self.account_holder = account_holder
#         self.balance = balance
#
#     def deposit(self, amount):
#         self.balance += amount
#
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             return amount
#         return 0
#
#
# class SavingsAccount(BankAccount):
#     def __init__(self, account_holder, balance=0, interest_rate=0.01):
#         super().__init__(account_holder, balance)
#         self.interest_rate = interest_rate
#     def apply_interest(self):
#         interest=self.balance*self.interest_rate
#         self.balance += interest
#         return f"计算完成，获得利息：{interest:.2f}，当前余额{self.balance:.2f}"
#     def withdraw(self, amount):
#         if amount<=0:
#             return "取款金额必须大于0"
#
#         total_amount=amount+1
#         if total_amount <= self.balance:
#             self.balance -= total_amount
#             return f"取出{amount}，手续费：1，余额{self.balance}"
#         else:
#             return"余额不足"
# sav=SavingsAccount("小明",1000,0.005)
# print(sav.balance)
# print(sav.withdraw(300))
# print(sav.withdraw(800))
# print(sav.apply_interest())
#
#
#
#     # 问题：
#     # a) 添加apply_interest()方法，计算利息
#     # b) 重写withdraw()，每次取款收取1元手续费
#
#
#
#
#
#
#
#
#
# #7.
# class Employee:
#     def __init__(self, name, base_salary):
#         self.name = name
#         self.base_salary = base_salary
#
#     def calculate_salary(self):
#         return self.base_salary
#
#
# class Manager(Employee):
#     def __init__(self, name, base_salary, bonus):
#         super().__init__(name, base_salary)
#         self.bonus = bonus
#
#     # 问题：重写calculate_salary，返回base_salary + bonus
#
#
# class SalesPerson(Employee):
#     def __init__(self, name, base_salary, sales):
#         super().__init__(name, base_salary)
#         self.sales = sales
#
#     def calculate_salary(self):
#             return self.base_salary+self.sales*0.1
#
# class Department():
#     def __init__(self, name, base_salary):
#
#     # 问题：重写calculate_salary，返回base_salary + sales * 0.1



# # 扩展问题：
# # 创建一个Department类，可以管理不同类型的员工并计算总工资
# class Employee:
#     def __init__(self, name, base_salary):
#         self.name = name
#         self.base_salary = base_salary
#
#     def calculate_salary(self):
#         return self.base_salary
#
#     def __str__(self):
#         return f"员工: {self.name}"
#
# class Manager(Employee):
#     def __init__(self, name, base_salary, bonus):
#         super().__init__(name, base_salary)
#         self.bonus = bonus
#
#     def calculate_salary(self):
#         return self.base_salary + self.bonus
#
#     def __str__(self):
#         return f"经理: {self.name} (底薪: {self.base_salary}, 奖金: {self.bonus})"
#
# class SalesPerson(Employee):
#     def __init__(self, name, base_salary, sales):
#         super().__init__(name, base_salary)
#         self.sales = sales
#
#     def calculate_salary(self):
#         return self.base_salary + self.sales * 0.1
#
#     def __str__(self):
#         return f"销售: {self.name} (底薪: {self.base_salary}, 销售额: {self.sales})"
#
# # 扩展：Department类
# class Department:
#     def __init__(self, name):
#         self.name = name
#         self.employees = []  # 存储员工列表
#
#     def add_employee(self, employee):
#         """添加员工到部门"""
#         self.employees.append(employee)
#         print(f"员工 {employee.name} 已添加到部门 {self.name}")
#
#     def remove_employee(self, employee_name):
#         """从部门移除员工"""
#         for employee in self.employees:
#             if employee.name == employee_name:
#                 self.employees.remove(employee)
#                 print(f"员工 {employee_name} 已从部门 {self.name} 移除")
#                 return
#         print(f"未找到员工 {employee_name}")
#
#     def calculate_total_salary(self):
#         """计算部门总工资"""
#         total = sum(employee.calculate_salary() for employee in self.employees)
#         return total
#
#     def get_employee_count(self):
#         """获取员工数量"""
#         return len(self.employees)
#
#     def list_employees(self):
#         """列出所有员工信息"""
#         print(f"\n=== {self.name}部门员工列表 ===")
#         if not self.employees:
#             print("暂无员工")
#             return
#
#         for i, employee in enumerate(self.employees, 1):
#             salary = employee.calculate_salary()
#             print(f"{i}. {employee} | 月薪: {salary:.2f}")
#
#     def get_salary_report(self):
#         """生成工资报表"""
#         print(f"\n=== {self.name}部门工资报表 ===")
#         total_salary = 0
#
#         for employee in self.employees:
#             salary = employee.calculate_salary()
#             total_salary += salary
#             print(f"{employee.name}: {salary:.2f}元")
#
#         print(f"部门总工资: {total_salary:.2f}元")
#         print(f"员工总数: {self.get_employee_count()}人")
#         print(f"平均工资: {total_salary / len(self.employees):.2f}元" if self.employees else "平均工资: 0元")
#
#         return total_salary
#
# # 测试代码
# if __name__ == "__main__":
#     # 创建员工
#     manager = Manager("张总", 15000, 5000)
#     sales1 = SalesPerson("小李", 8000, 50000)
#     sales2 = SalesPerson("小王", 8000, 80000)
#     normal_employee = Employee("小赵", 6000)
#
#     # 创建部门
#     sales_department = Department("销售部")
#
#     # 添加员工到部门
#     sales_department.add_employee(manager)
#     sales_department.add_employee(sales1)
#     sales_department.add_employee(sales2)
#     sales_department.add_employee(normal_employee)
#
#     # 显示员工列表
#     sales_department.list_employees()
#
#     # 生成工资报表
#     sales_department.get_salary_report()




#
# # #8.
# class UIComponent:
#     def __init__(self, x, y, width, height):
#         self.x = x
#         self.y = y
#         self.width = width
#         self.height = height
#
#     def render(self):
#         return f"渲染基础组件在({self.x}, {self.y})"
#
#
# class Button(UIComponent):
#     def __init__(self, x, y, width, height, text):
#         super().__init__(x, y, width, height)
#         self.text = text
#
#     def render(self):
#         # 问题：如何既调用父类的render又添加按钮特有渲染？
#
#         return f"按钮 '{self.text}' + {super().render()}"
#
# class ImageButton(Button):
#     def __init__(self, x, y, width, height, text, image_url):
#         super().__init__(x, y, width, height, text)
#         self.image_url = image_url
#
#     def render(self):
#         # 问题：实现三层继承的render方法
#         return f"图片'{self.text}'{super().render()} [图片: {self.image_url}]"
#
# imag=ImageButton(10,20,30,40,"下载",50)
# print(imag)
# print(imag.render())


#
#

#9.
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.energy = 100

    def eat(self):
        self.energy = min(100, self.energy + 20)
        return f"{self.name}进食，能量恢复"

    def make_sound(self):
        return "动物发出声音"


class Mammal(Animal):
    def __init__(self, name, species, fur_color):
        super().__init__(name, species)
        self.fur_color = fur_color

    def run(self):
        if self.energy >= 10:
            self.energy -= 10
            return f"{self.name}在奔跑"
        return f"{self.name}太累了，无法奔跑"


class Bird(Animal):
    def __init__(self, name, species, wing_span):
        super().__init__(name, species)
        self.wing_span = wing_span

    def fly(self):
        if self.energy >= 15:
            self.energy -= 15
            return f"{self.name}在飞翔"
        return f"{self.name}太累了，无法飞翔"

class Lion(Mammal):
    def make_sound(self):
        return "吼"
    pass
class Eagle(Bird):
    def make_sound(self):
        return"叽叽喳喳"
    pass



# 问题：
# a) 创建Lion类继承Mammal，重写make_sound
# b) 创建Eagle类继承Bird，重写make_sound
# c) 创建一个函数，接受动物列表，让所有动物进食

#
#
#
# #10.
# class GameCharacter:
#     def __init__(self, name, health, attack_power):
#         self.name = name
#         self.health = health
#         self.attack_power = attack_power
#
#     def attack(self, target):
#         target.health -= self.attack_power
#         return f"{self.name}攻击{target.name}，造成{self.attack_power}点伤害"
#
#     def is_alive(self):
#         return self.health > 0
#
#
# class Warrior(GameCharacter):
#     def __init__(self, name, health, attack_power, armor):
#         super().__init__(name, health, attack_power)
#         self.armor = armor
#
#     def attack(self, target):
#         # 战士攻击力有50%几率翻倍
#         pass
#
#     def take_damage(self, damage):
#         # 战士受到伤害减少armor值
#         pass
#
#
# class Mage(GameCharacter):
#     def __init__(self, name, health, attack_power, mana):
#         super().__init__(name, health, attack_power)
#         self.mana = mana
#
#     def cast_spell(self, target, spell_cost):
#         # 法师可以施法，消耗mana但造成更高伤害
#         pass
#
# # 问题：实现完整的战斗系统，包括不同的职业特性



# #使用给定的整数n，编写程序生成一个包含（i，i*i）的字典，盖子点包含从1到n之间的整数（两者都包含，然后打印字典。假设想程序提供以下输入：8则输出为：{1：1，2：4，3：9，4：16，5：25，6：36，7：49，8：64}
# n=int(input("请输入一个数字："))
# result_dict={i:i*i for i in range(1,n+1)}
# print(result_dict)


# #编写一个程序，该程序接收控制台以逗号分隔的数字序列，并生成包含每个数字的列表和元组，假设，向程序提供以下输入：34岁,67年,55岁,33岁,12日,98年;则输出为:[34'，67'，'55'，33'，'12'，98'](34'，'67'，'55'，'33'，'12'，'98')
# import re
# n=input("请输入以逗号分隔的数字序列：\n")
# numbers=re.findall(r'\d+',n)
# result_list=numbers
# result_tuple=tuple(numbers)
#
# print("列表：",result_list)
# print("元组：",result_tuple)


# #定义一个至少有两个方法的类：一、getString：从控制台输入获取字符串；二、printString：打印大写,并写出简单的测试函数来测试类方法字母的字符串，并写出简单的测试函数来测试类方法。
# class StringAn:
#     def __init__(self):
#         self.String=""
#
#     def getString(self):
#         self.String =input("请输入一个字符串：")
#
#     def printString(self):
#         print(self.String.upper())
#
# def testString():
#     an = StringAn()
#     an.getString()
#     an.printString()
#
# testString()


# #编写一个程序，根据给定的公式计算并打印值：。其中，假设C=50。H=30。D是一个变量，它的值应该以逗号分隔的序列输入到程序中。例：程序的输入序列为（以逗号分隔）：100，150，180；则程序输出为：18，22，24；
# import math
#
#
# def calculate_q_values_compact():
#     """
#     简洁版本的Q值计算程序
#     """
#     # 定义常量
#     C, H = 50, 30
#
#     # 获取输入并处理
#     d_values = [int(x.strip()) for x in input("请输入D值的序列（以逗号分隔）: ").split(',')]
#
#     # 使用列表推导式计算所有Q值
#     results = [str(round(math.sqrt((2 * C * d) / H))) for d in d_values]
#
#     # 输出结果
#     print("计算结果为:", ', '.join(results))
#     return results
#
#
# # 运行简洁版本
# if __name__ == "__main__":
#     calculate_q_values_compact()



# #需求：编写一个程序，计算a+aa+aaa+aaaa+的值，其中a是一个数字，且加数的个数由键盘输入决定。例如，当a=2且共有5个数相加时，表达式为2+22+222+2222+22222。
# #用户输入数据：
# inp2=int(input("请输入您的数字："))
# inp=int(input("输入加数的个数为："))
#
# #定义保存当前的项
# term1=0
# #定义变量用于保存总和
# result=0
#
# #循环生成生成每项的值
# for i in range(1,inp+1):
#     #print(i)
#     term1 = term1*10 + inp2
#
#     #总和
#     result += term1
#
# print(result)



# # 需求：定义一个名为factorial的函数，该函数用于计算并返回给定整数的阶乘值。
# # 阶乘：一个正整数的阶乘是所有小于及等于该数的正整数的积，0的阶乘为1。
# # 示例：5的阶乘：1*2*3*4*5;10的阶乘：1*2*3*4*5*6*7*8*9*10。
# def factorial(n):
#     result=1
#     #判断n是否小于0（负数没有阶乘）
#     if n<0:
#         return"没有阶乘！"
#
#     for i in range(1,n+1):
#         print(i)
#
#         result *= i
#     return result
#
# print(factorial(5))




#需求：定义一个函数，该函数用于计算并返回给定半径的圆的面积（要求结果保留两位小数）。
import math  #导入manth模块，用于获取圆周率

r=int(input("请输入所求圆的半径："))
def rpi(r):
    #保留两位小数  round（浮点数，小数点后要保留的小数位数）
    p = round(math.pi * r ** 2,2)
    return p

print("该半径的圆面积为:",rpi(r))