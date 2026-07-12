# for 临时变量 in 待处理数据集（序列）：
# 循环满足条件应做的事情1
# 循环满足条件应做的事情2
# 循环满足条件应做的事情 N
# ・・・
# for 临时变量 in 待处理数据集（序列）：
# 中
# 循环满足条件应做的事情1
# 楯环满足条件应做的事情2
# 循环满足条件应做的事情 N
# i=0
# for i in range(1,100):
#     print(f"今天是向小美表白的第{i}天，加油坚持")
#     for J in range (1,11):
#         print(f"给小美送得第{J}朵玫瑰花")
#
#     print("小美我喜欢你")
# print(f"第{i}天，表白成功")
i=1
L=1
for i in range(1,10):
    for L in range(1,i+1):
        print(f"{L}*{i}={i*L}\t",end="")
    print()


