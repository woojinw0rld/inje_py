import random

rand1=random.randint(0,99)

user_rNum=int(input("번호입력: "))

dir1 = rand1//10
dir2 = rand1%10

diu1 = user_rNum//10
diu2 = user_rNum%10

print("번호: ", rand1)

if dir1 == diu1 and dir2 == diu2:
    print("100만원")
elif dir1 == diu1 or dir2 == diu2:
    print("50만원")
else:
    print("꽝")
