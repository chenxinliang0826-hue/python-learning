money=10000
for i in range(1,21):
    import random
    score=random.randint(1,10)

    if score<5:
        print("员工{i}绩效分{score},不发工资下一位")
        continue
    if money>=score:
        money-=1000
        print(f"员工{i},满足条件发放员工1000元")
    else:
        money==0
        print(f"余额不足，当前余额{money}元，不足以发工资，不发了下个月再来")
        break
