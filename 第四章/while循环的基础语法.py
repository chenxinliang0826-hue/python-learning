# #设置一个范用1-100於随机整数变量，通过me篮坏，配合inpt语句，判断输入的数字是杏等于随机数
# • 尤限次机公，直剑猪中为山
# • 每一次猜不中，会提示大了或小了
# • 猜完数字后，提示猜了几次
# • 提示：
# • 无限次机会，終止条件不适合用数字累加來判折
# • 可以考忠布尔类型本身（True or Palae）
# •需要提示几次猜中，就需要提供数字累加功能
# • 随机数可以使用：import random
#                 num = random. randint(1, 100)
import random
num=random.randint(1,100)
count=0
flag=True
while flag:
      guess_num=int(input("请输入你猜测的数字："))
      count+=1
      if guess_num==num:
          print("猜中了")
          flag=False
      else:
          if guess_num>num:
              print("你猜测的数字大了")
          if guess_num<num:
              print("你猜测的数字小了")
print(f"你共计猜测了{count}")
