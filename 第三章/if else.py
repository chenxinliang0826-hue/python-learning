#if else组合使用判断语句
age=int(input("请输入你的年龄："))
if age>=18:
    print("您已经是成年人，需要买票10元")
else:
    print("您未成年可以免费游玩")
#1.ifelse 语句，其中if和其代码块，条件满足时执行
# else搭配if的判断条件，当不满足的时候执行
#2.if else语句的注意事项：
#• else不需要判断条件，当if的条件不满足时，else执行
#• else的代码块，同样要4个空格作为缩进
print("欢迎来到黑马动物园")
high=int(input("请输入你的身高："))
if high>=120:
    print("你呢身高超出120，游玩需要购票10元")
else:
    print("您的身高未超出120，可以免费游玩。")
print("祝你游玩愉快！")