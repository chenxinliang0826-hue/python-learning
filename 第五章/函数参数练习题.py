print("欢迎来到黑马程序员！请你出示你的健康码和72小时核酸证明")
def  num(hit):
     if hit<=37.5:
         print(f"体温测量中，您的体温是{hit},体温正常请进！")
     else:
         print(f"体温测量中，您的体温是{hit}，需要隔离")

num(37.5)



