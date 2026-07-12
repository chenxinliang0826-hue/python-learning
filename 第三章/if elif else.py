#if条件1：
#   条件1满足应做的事情条件1满足应做的事情
#e1if条件2：
#    条件2满足应做的事情涤件2满足应做的事情
#•••••.
#elif 条件N：
#     条件N满足应做的事情条件N满足应做的事情
#else：
#    所有条件都不满足应做的事情所有条件都不满足应做的事情
from ipaddress import v4_int_to_packed

height=int(input("请输入你的身高（cm):"))
vip_level=int(input("请输入你的VIP登记（1-5）"))
day=int(input("请输入今天的日期（1-31）"))
if height>=130:
    print("您的身高小于130cm,可以免费游玩。")
elif vip_level>=3:
    print("您的VIP等级大于等于3级，可以免费游玩")
elif day==1:
    print("今天是1号免费日，可以免费游玩。")
else:
    print("不好意思所有条件都不满足，需要购票10元")
  