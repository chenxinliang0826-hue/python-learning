#不用内置函数
#定义：已经组织好的，可重复利用，针对特定功能
str1="itheima"
str2="itcast"
str3="python"
def my_len(data):
    count=0
    for i in data:
        count+=1
my_len(str1)
my_len(str2)
my_len(str3)
# 为了得到一个针对特定需求、可供重复利用的代码段
# 提高程序的复用性，减少重复性代码。提高开发效率