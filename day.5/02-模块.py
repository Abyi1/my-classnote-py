#模块
#含义：一个py文件就是一个模块，即导入一个模块本质上就是执行一个py文件

#1.模块的好处：
#提高可维护性  可重复用  避免函数名和变量名冲突

# #2.分类
# #1.内置模块：标准库   python解释器给提供的
# #如:random time os logging
# #查看内置函数
# import builtins
# print(dir(builtins))

#2.库   第三方模块
#安装  cmd窗口输入pip install  模块名

#3.自定义模块
#即直接在项目中定义的模块
#注意：命名要遵循标识符规定以及变量的命名规范，并且不要与内置模块起冲突，否则将导致模块功能无法使用

#3.3 导入模块
#3.3.1方式一
#导入模块：    #注意：可以一个import导入多个模块，但是最好是一个模块单独使用一个import
#imprt 模块名
#调用功能：
# #模块名.功能名
# import pytest

# #调用pytest模块中的name变量
# print(pytest.name)


# #3.3.2方式二：  from...import...
# #语法：
# #从模块中导入指定的部分
# #from 模块名 import 功能1，功能2
#
# #调用功能
# #直接输入功能即可，不需要添加模块名
# from pytest import funa #在这里导入函数名，加逗号   #导入函数只需要函数名，不需要加上小括号
# funa()
# print(name)  #没有导入就会报错
# #import后面需要导入的功能
# #funb()     #会报错 ，没有导入funb
#
#
# #3.3.3 方式三：  from...import...
# #语法：from 模块名 import *
# from pytest import *
# funa()
# funb()
# print(name)
# #注意：不建议过多使用from...import...声明，有时候命名冲突会造成一些错误


# #3.3.4 as起别名
# #语法：import 模块名 as 别名
# #给模块起别名
# #import pytest as pt
# #调用模块中的funa（）
# pt.funa()
# #打印模块中name变量
# print(pt.name)
# #2.as给功能起别名
# #语法：from 模块名 import 功能 as 别名
# from pytest import funa as a,name,funb as b
# a()
# print(name)
# b()
# #注意：导入多个功能，使用逗号将功能与功能隔开，后面的功能也可以取别名：功能名 as 别名


#3.4 内置全局变量  __name__
#3.4.1 语法：
#if __name__ == "__main__":
#3.4.2 作用
#用来控制py文件在不同的应用场景执行不同的逻辑
#
# #3.4.3 __name__
# #1.文件在当前程序执行（即自己执行自己）：__name__ == "__main__"
# #2.文件被当作模块被其他文件导入：__name__==模块名
# import pytest2
# pytest2.test()
# #注意：被当作模块导入时，__name__ == "__main__"下面的代码不会被显示出来

#4.  包
#4.1 含义：就是项目结构中的文件夹/目录
#4.2 与普通文件夹的区别：包是含有__init__.py的文件夹
#4.3 作用：将有练习的模块放到同一文件夹下，有效避免模块名称冲突问题，让结构更清晰。
#4.4 新建包：右键项目名-》new-》python 包

#4.5 import导入包时，首先执行__init__.py文件的代码
#导包方式一：
#import pack_01

# #导包方式二：
# from pack_01 import register
# register.reg()

#4.6 #不建议在init文件中写大量代码,尽量保证init文件的内容简单
#4.7 __all__：本质上是一个列表，列表里面的元素就代表要导入的模块
#作用：可以控制要引入的东西
from pack_01 import register,login
register.reg()
login.log()
#4.8 包的本质依然是模块，包又可以包含包


