# print("hello",end="")
# print("world",end="")

# print("hello\tword")
# print("itheima\tbest")
#1控制行的循环 2控制每一行输出的循环
#99乘法表：
i=1
while i<=9:
     j=1
     while j<=i:
        print(f"{j}*{i}={j*i}\t",end="")
        j+=1

     print()
     i+=1