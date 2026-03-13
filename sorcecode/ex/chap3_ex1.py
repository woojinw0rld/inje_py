import math
num = int(input("x입력: "))
output=(num**4)-(9*(num**3))+(num**2)
output1=4/3*math.pi*(num**3)
num1=int(input("a입력: "))
num2=int(input("c입력: "))
output2=(-1*num+(((num**2)-(4*num1*num2))**0.5))/(2*num1)

print(output, output1, output2)