import random

x=random.randint(1,100)
y=random.randint(1,100)

sub = x-y
u_input=int(input(str(x)+"-"+str(y)+"= "))

if sub==u_input:
    print("정답!")
else:
    print("오답!")