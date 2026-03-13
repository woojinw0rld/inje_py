import math

num1 = int(input("r: "))
num2 = int(input("h: "))

s=math.pi*(num1**2)*num2
s=round(s, 3) #3번째 자리까지 반올림
print(s)