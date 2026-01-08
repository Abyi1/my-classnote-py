#异常：是一个事件，这个事件在程序执行过程中发生，影响了程序的正常执行
#异常处理最终目的：让程序在有异常时，仍能够正常运行
#异常处理格式一： try...except
#方法1
# try:
#     print(a)
# except:     #基类异常
#     print('出现错误')
# b=10
# print(b)
#
# #方法2
# try:
#     print(a)
# except NameError as e:   #指定捕获异常类型为NameError，取别名为e
#     print(e)
# b=10
# print(b)
#
#
# #方法3
# try:
#     print(a)
# except Exception as e:     #万能异常Exception  可以捕获任意异常
#     print(e)
#
#
# #方法4：多分支异常
# try:
#     print(a)
# except IndexError as e:
#     print(e)
# except KeyError as e:
#     print(e)
# except NameError as e:
#     print('有命名错误')


# #异常处理格式二： try except else
# #else 只有在没有异常时才会执行的代码。可以把except理解为if，except和else不同时执行
# dic={'name':'zs'}
# try:
#     print(dic['name'])
# except Exception:
#     print('出现错误')
# else:
#     print('没有捕获到异常')
#
# #异常处理格式三：
# #try...finally
# try:
#     print(a)
# except NameError:
#     print('出现错误')
# finally:
#     print('哈哈哈哈')


# #异常处理格式四：--完整捕获异常
# try:
#     n=int(input('请输入一个整数'))
#     print(10/n)
# except ValueError:
#     print('请输入正确数据')
# except Exception as e:
#     print('未知错误%s'%e)
# else:
#     print('没有异常时才会执行的代码')
# finally:
#     print('无论有无异常，都会执行的代码')
#
#
# #异常传递：在主函数中设置“异常捕获”机制，调用子函数


#抛出异常
#主动抛出异常的步骤：
#1.创建一个Exception（‘。。。’）的对象
#2.raise 抛出这个对象
#例子：
def user():
    pwd=input('请输入密码：')
    if len(pwd)>=6:   #判断密码长度是否大于等于6位数
        return pwd
    #创建一个异常对象
    ex=Exception('长度不够')
    raise ex
try:
    upwd=user()   #函数的返回值会返回到函数的调用处
    print(upwd)
except Exception as e:
    print('错误：%s'%e)



