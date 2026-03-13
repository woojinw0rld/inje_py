num1 = int(input("이자율 %: "))
num2 = int(input("원금: "))
num3 = int(input("기간: "))

per= num1/100
s = num2*(1+per)**num3
s*=10000
s=round(s)
print(s)