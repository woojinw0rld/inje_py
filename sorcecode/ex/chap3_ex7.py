num1=int(input("정수 입력4자리: "))

f=num1//1000
s=(num1//100)%10
t=(num1//10)%10
g=num1%10

sum=f+s+t+g

print(sum)