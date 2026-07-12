# 1. range语句的功能是：
# 获得一个数字序列
# 2. range语句的语法格式：
# 日
# 语法1：
# range (num)
# 语法2：
# range （num1,num2）
# 语法3：
# range (num1, num2, step)
# 3.range语句的注意事项：
# •语法1从0开始，到num结束（不含num本身）
# •语法2从num1开始，到num2结束（不含num2本身）
# • 语法3从num1开始，到num2结束（不含num2本身）
# ，步长以step值为准
count=0
n=1
for X in range(1,100):
    if X==2*n:
       count+=1
       n+=1
print(f"共计有{count}个偶数")