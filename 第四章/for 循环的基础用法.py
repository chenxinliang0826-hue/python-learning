#for 循环的基础语法
# 基础语法
# rang语句
# 变量作用域

# 除了while循环语句外，Python同样提供了for循环语句。
# 两者能完成的功能基本差不多，但仍有一些区别：
# • While循环的循环条件是自定义的，自行控制循环条件
# • for循环是一种”轮询” 机制，是对一批内容进行”逐个处理”

#程序中的for循环：
#for临时变量in 待处理数据集日
# 循环满足条件时执行的代码
# name="cxl"
# for x in name:
#     print(x)
name="itheima is a brand of itcast"
count=0
for x in name:
    if x=="a":
       count+=1
print(f"共计有{count}个a")